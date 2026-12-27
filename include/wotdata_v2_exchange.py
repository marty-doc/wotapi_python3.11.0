"""Verified, size-bounded WOTDATA v2 level export/import packages."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any, Iterator

from .wotdata_v2_manager import WOTDataV2Manager
from .wotdata_v2_storage import MAX_FILE_SIZE_BYTES, WOTDataStorageError
from .wotdata_v2_validator import LEVELS, WOTDataValidationError, validate_record

PACKAGE_FORMAT = "WOTDATA_LEVEL_PACKAGE"
PACKAGE_VERSION = 1
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class WOTDataExchangeError(ValueError):
    """Raised when a portable WOTDATA package is invalid or unsafe."""


def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_package_file(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\" in relative:
        raise WOTDataExchangeError("Invalid package file path")
    pure = PurePosixPath(relative)
    if pure.is_absolute() or any(part in ("", ".", "..") for part in pure.parts):
        raise WOTDataExchangeError("Package file path must be relative and contained")
    if pure.suffix not in (".jsonl", ".json", ".md"):
        raise WOTDataExchangeError("Package contains a disallowed file extension")
    target = root.joinpath(*pure.parts)
    if target.is_symlink():
        raise WOTDataExchangeError("Symbolic links are not allowed in packages")
    resolved = target.resolve()
    try:
        resolved.relative_to(root.resolve())
    except ValueError as exc:
        raise WOTDataExchangeError("Package file escapes package root") from exc
    return resolved


def _iter_package_records(package_root: Path, manifest: dict[str, Any],
                          max_file_size: int) -> Iterator[dict[str, Any]]:
    for item in manifest["files"]:
        relative = item["path"]
        path = _safe_package_file(package_root, relative)
        if not path.is_file():
            raise WOTDataExchangeError(f"Missing package file: {relative}")
        size = path.stat().st_size
        if size != item["size_bytes"] or size > max_file_size:
            raise WOTDataExchangeError(f"File size mismatch or limit exceeded: {relative}")
        if _sha256_file(path) != item["sha256"]:
            raise WOTDataExchangeError(f"SHA-256 mismatch: {relative}")
        if path.suffix != ".jsonl":
            continue
        with path.open("r", encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise WOTDataExchangeError(
                        f"Invalid JSONL at {relative}:{line_number}"
                    ) from exc
                if not isinstance(record, dict):
                    raise WOTDataExchangeError(
                        f"JSONL row is not an object at {relative}:{line_number}"
                    )
                yield record


class WOTDataV2Exchange:
    """Export/import complete research levels without copying derived indexes."""

    def __init__(self, manager: WOTDataV2Manager):
        self.manager = manager

    def export_level(self, level: str, destination: str | Path) -> dict[str, Any]:
        """Write a new portable package directory; destination must not exist."""
        if level not in LEVELS:
            raise WOTDataExchangeError(f"Unknown research level: {level}")
        destination = Path(destination).expanduser().absolute()
        if destination.exists():
            raise WOTDataExchangeError("Export destination already exists")
        destination.parent.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix=".wotdata-export-", dir=str(destination.parent)))
        files: list[dict[str, Any]] = []
        counts = {"Entity": 0, "Evidence": 0, "Relation": 0, "ScanRun": 0}
        shard_number = 0
        stream = None
        current_size = 0
        current_path: Path | None = None

        def finish_shard() -> None:
            nonlocal stream, current_path, current_size
            if stream is None or current_path is None:
                return
            stream.flush()
            os.fsync(stream.fileno())
            stream.close()
            relative = current_path.relative_to(stage).as_posix()
            files.append({
                "path": relative,
                "size_bytes": current_path.stat().st_size,
                "sha256": _sha256_file(current_path),
            })
            stream = None
            current_path = None
            current_size = 0

        try:
            for record in self.manager.iter_records():
                if record.get("level") != level:
                    continue
                validate_record(record)
                payload = _json_bytes(record)
                if len(payload) > self.manager.storage.max_file_size:
                    raise WOTDataExchangeError(
                        f"Record exceeds file-size limit: {record.get('id')}"
                    )
                if stream is None or current_size + len(payload) > self.manager.storage.max_file_size:
                    finish_shard()
                    shard_number += 1
                    current_path = stage / f"records_{shard_number:04d}.jsonl"
                    stream = current_path.open("wb")
                stream.write(payload)
                current_size += len(payload)
                counts[record["record_type"]] += 1
            finish_shard()

            manifest = {
                "format": PACKAGE_FORMAT,
                "package_version": PACKAGE_VERSION,
                "database_format_version": 2,
                "schema_version": 1,
                "level": level,
                "encoding": "UTF-8",
                "max_file_size_bytes": self.manager.storage.max_file_size,
                "record_counts": counts,
                "record_count": sum(counts.values()),
                "files": files,
            }
            manifest_payload = (json.dumps(
                manifest, ensure_ascii=False, sort_keys=True, indent=2
            ) + "\n").encode("utf-8")
            if len(manifest_payload) > self.manager.storage.max_file_size:
                raise WOTDataExchangeError("Package manifest exceeds file-size limit")
            (stage / "manifest.json").write_bytes(manifest_payload)
            os.replace(str(stage), str(destination))
            return manifest
        except Exception:
            if stream is not None:
                stream.close()
            shutil.rmtree(stage, ignore_errors=True)
            raise

    def verify_package(self, package: str | Path) -> dict[str, Any]:
        """Verify package structure, hashes, record schemas, level and counts."""
        root = Path(package).expanduser().resolve()
        if not root.is_dir() or root.is_symlink():
            raise WOTDataExchangeError("Package must be an existing directory")
        manifest_path = root / "manifest.json"
        if not manifest_path.is_file() or manifest_path.is_symlink():
            raise WOTDataExchangeError("Package manifest.json is missing")
        if manifest_path.stat().st_size > self.manager.storage.max_file_size:
            raise WOTDataExchangeError("Package manifest exceeds file-size limit")
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise WOTDataExchangeError("Package manifest is not valid UTF-8 JSON") from exc
        if not isinstance(manifest, dict):
            raise WOTDataExchangeError("Package manifest must be a JSON object")
        if (manifest.get("format") != PACKAGE_FORMAT
                or manifest.get("package_version") != PACKAGE_VERSION
                or manifest.get("database_format_version") != 2
                or manifest.get("schema_version") != 1):
            raise WOTDataExchangeError("Unsupported WOTDATA package format/version")
        level = manifest.get("level")
        if level not in LEVELS:
            raise WOTDataExchangeError("Package contains an unknown research level")
        files = manifest.get("files")
        if not isinstance(files, list):
            raise WOTDataExchangeError("Package files must be a list")
        seen_paths: set[str] = set()
        for item in files:
            if not isinstance(item, dict):
                raise WOTDataExchangeError("Invalid package file entry")
            relative = item.get("path")
            path = _safe_package_file(root, relative)
            if relative in seen_paths or path.suffix != ".jsonl":
                raise WOTDataExchangeError("Duplicate or unsupported package data file")
            seen_paths.add(relative)
            if not isinstance(item.get("size_bytes"), int) or item["size_bytes"] < 0:
                raise WOTDataExchangeError("Invalid package file size")
            if not isinstance(item.get("sha256"), str) or not _SHA256_RE.fullmatch(item["sha256"]):
                raise WOTDataExchangeError("Invalid SHA-256 value in package manifest")

        actual_files = set()
        for path in root.rglob("*"):
            if path.is_symlink():
                raise WOTDataExchangeError("Symbolic links are not allowed in packages")
            if path.is_file():
                relative = path.relative_to(root).as_posix()
                if path.suffix not in (".jsonl", ".json", ".md"):
                    raise WOTDataExchangeError(f"Disallowed package file: {relative}")
                if relative != "manifest.json":
                    actual_files.add(relative)
        if actual_files != seen_paths:
            raise WOTDataExchangeError("Package contains missing or unlisted files")

        counts = {"Entity": 0, "Evidence": 0, "Relation": 0, "ScanRun": 0}
        seen_ids: set[str] = set()
        for record in _iter_package_records(root, manifest, self.manager.storage.max_file_size):
            validate_record(record)
            if record.get("level") != level:
                raise WOTDataExchangeError("Record level does not match package level")
            if record["id"] in seen_ids:
                raise WOTDataExchangeError(f"Duplicate record ID in package: {record['id']}")
            seen_ids.add(record["id"])
            counts[record["record_type"]] += 1
        if counts != manifest.get("record_counts") or sum(counts.values()) != manifest.get("record_count"):
            raise WOTDataExchangeError("Package record counts do not match its manifest")
        return manifest

    def import_level(self, package: str | Path) -> dict[str, Any]:
        """Verify everything before writing; identical IDs are skipped, conflicts rejected."""
        manifest = self.verify_package(package)
        root = Path(package).expanduser().resolve()
        skipped = 0
        pending_count = 0
        # Preflight is streaming: do not retain potentially huge record payloads.
        for record in _iter_package_records(root, manifest, self.manager.storage.max_file_size):
            existing = self.manager.get_record(record["id"])
            if existing is None:
                pending_count += 1
            elif existing == record:
                skipped += 1
            else:
                raise WOTDataExchangeError(
                    f"Import ID conflict with different content: {record['id']}"
                )

        imported = 0
        # Re-read the verified package and append only records not already present.
        for record in _iter_package_records(root, manifest, self.manager.storage.max_file_size):
            if self.manager.get_record(record["id"]) is None:
                self.manager.store_record(record)
                imported += 1
        self.manager.save_indexes()
        return {
            "level": manifest["level"],
            "imported": imported,
            "skipped_identical": skipped,
            "total_records": manifest["record_count"],
        }
