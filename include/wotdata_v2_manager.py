"""Public manager facade for the standalone WOTDATA v2 file engine."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterator

from .wotdata_v2_index import WOTDataIndex
from .wotdata_v2_storage import MAX_FILE_SIZE_BYTES, WOTDataStorage, WOTDataStorageError
from .wotdata_v2_validator import LEVELS, WOTDataValidationError, validate_record


class WOTDataV2Manager:
    """Single-writer manager for a portable MD/JSON/JSONL knowledge base."""

    COLLECTIONS = {
        "Entity": ("entities", "entities"),
        "Evidence": ("evidence", "evidence"),
        "Relation": ("relations", "relations"),
        "ScanRun": ("scan_runs", "scan_runs"),
    }

    def __init__(self, root: str | Path, max_file_size: int = MAX_FILE_SIZE_BYTES,
                 auto_rebuild_index: bool = True):
        self.root = Path(root).resolve()
        self.storage = WOTDataStorage(self.root, max_file_size=max_file_size)
        self.index = WOTDataIndex(self.storage)
        self._manifest = self.storage.read_json("manifest.json")
        if not isinstance(self._manifest, dict) or self._manifest.get("format_version") != 2:
            raise WOTDataStorageError("Missing or unsupported WOTDATA v2 manifest.json")
        if self._manifest.get("max_file_size_bytes") != MAX_FILE_SIZE_BYTES:
            raise WOTDataStorageError("Manifest file-size limit does not match v2 contract")
        if auto_rebuild_index:
            try:
                loaded = self.index.load()
            except (OSError, ValueError, WOTDataStorageError):
                loaded = 0
            if not loaded:
                self.rebuild_indexes()

    def _collection_path(self, record: dict[str, Any]) -> tuple[str, str]:
        kind = record["record_type"]
        if kind not in self.COLLECTIONS:
            raise WOTDataValidationError(f"Unsupported record type: {kind}")
        if kind == "ScanRun":
            return "scan_runs/history", "scan_runs"
        level = record["level"]
        if level not in LEVELS:
            raise WOTDataValidationError(f"Unknown research level: {level}")
        folder, prefix = self.COLLECTIONS[kind]
        if kind == "Evidence":
            source_kind = record["source"]["kind"]
            return f"data/{level}/{folder}/{source_kind}", prefix
        return f"data/{level}/{folder}", prefix

    def store_record(self, record: dict[str, Any]) -> tuple[str, int]:
        """Validate and append a primary record, updating the in-memory index."""
        validate_record(record)
        existing = self.get_record(record["id"])
        if existing is not None:
            if existing == record:
                location = self.index.locate(record["id"])
                assert location is not None
                return location
            raise WOTDataValidationError(
                f"Duplicate record ID with different content: {record['id']}"
            )
        directory, prefix = self._collection_path(record)
        path, line = self.storage.append_jsonl(directory, prefix, record)
        self.index.add(record, path, line)
        return path, line

    def store_entity(self, record: dict[str, Any]) -> tuple[str, int]:
        return self._store_as(record, "Entity")

    def store_evidence(self, record: dict[str, Any]) -> tuple[str, int]:
        return self._store_as(record, "Evidence")

    def store_relation(self, record: dict[str, Any]) -> tuple[str, int]:
        return self._store_as(record, "Relation")

    def store_scan_run(self, record: dict[str, Any]) -> tuple[str, int]:
        return self._store_as(record, "ScanRun")

    def _store_as(self, record: dict[str, Any], kind: str) -> tuple[str, int]:
        validate_record(record, expected_type=kind)
        return self.store_record(record)

    def get_record(self, record_id: str) -> dict[str, Any] | None:
        location = self.index.locate(record_id)
        if location is None:
            return None
        path, target_line = location
        for line, record in self.storage.iter_jsonl(path):
            if line == target_line:
                return record if record.get("id") == record_id else None
        return None

    def iter_records(self, record_type: str | None = None) -> Iterator[dict[str, Any]]:
        for level in sorted(LEVELS):
            for kind, (folder, prefix) in self.COLLECTIONS.items():
                if kind == "ScanRun" or (record_type and kind != record_type):
                    continue
                if kind == "Evidence":
                    base = self.storage.resolve(f"data/{level}/{folder}")
                    if not base.exists():
                        continue
                    directories = sorted(p for p in base.iterdir() if p.is_dir())
                    for source_dir in directories:
                        for shard in self.storage.list_shards(source_dir.relative_to(self.root), prefix):
                            for _, record in self.storage.iter_jsonl(shard):
                                yield record
                else:
                    for shard in self.storage.list_shards(f"data/{level}/{folder}", prefix):
                        for _, record in self.storage.iter_jsonl(shard):
                            yield record
        if record_type in (None, "ScanRun"):
            for shard in self.storage.list_shards("scan_runs/history", "scan_runs"):
                for _, record in self.storage.iter_jsonl(shard):
                    yield record

    def iter_level_records(self, level: str,
                           record_type: str | None = None) -> Iterator[dict[str, Any]]:
        """Iterate only shards belonging to one research level."""
        if level not in LEVELS:
            raise WOTDataValidationError(f"Unknown research level: {level}")
        for kind, (folder, prefix) in self.COLLECTIONS.items():
            if kind == "ScanRun" or (record_type and kind != record_type):
                continue
            base = self.storage.resolve(f"data/{level}/{folder}")
            if not base.exists():
                continue
            scan_dirs = (sorted(path for path in base.iterdir() if path.is_dir())
                         if kind == "Evidence" else [base])
            for scan_dir in scan_dirs:
                for shard in self.storage.list_shards(scan_dir.relative_to(self.root), prefix):
                    for _, record in self.storage.iter_jsonl(shard):
                        yield record

    def rebuild_indexes(self) -> int:
        """Rebuild lookup maps from primary shards in one streaming pass."""
        self.index.clear()
        count = 0
        for level in sorted(LEVELS):
            for kind, (folder, prefix) in self.COLLECTIONS.items():
                if kind == "ScanRun":
                    continue
                base = self.storage.resolve(f"data/{level}/{folder}")
                if not base.exists():
                    continue
                scan_dirs = [base] if kind != "Evidence" else sorted(
                    path for path in base.iterdir() if path.is_dir()
                )
                for scan_dir in scan_dirs:
                    for shard in self.storage.list_shards(scan_dir.relative_to(self.root), prefix):
                        for line, record in self.storage.iter_jsonl(shard):
                            self.index.add(record, shard, line)
                            count += 1
        for shard in self.storage.list_shards("scan_runs/history", "scan_runs"):
            for line, record in self.storage.iter_jsonl(shard):
                self.index.add(record, shard, line)
                count += 1
        return count

    def save_indexes(self) -> list[str]:
        return self.index.save("indexes")

    def find_by_name(self, qualified_name: str) -> list[dict[str, Any]]:
        return [record for record_id in self.index.find_name(qualified_name)
                if (record := self.get_record(record_id)) is not None]

    def find_by_type(self, entity_type: str) -> list[dict[str, Any]]:
        return [record for record_id in self.index.find_type(entity_type)
                if (record := self.get_record(record_id)) is not None]

    def find_evidence(self, entity_id: str) -> list[dict[str, Any]]:
        return [record for record_id in self.index.find_evidence(entity_id)
                if (record := self.get_record(record_id)) is not None]

    def validate_files(self) -> dict[str, Any]:
        oversized = []
        invalid_jsonl = []
        file_count = 0
        for path in self.root.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix not in {".md", ".json", ".jsonl"}:
                continue
            file_count += 1
            relative = path.relative_to(self.root).as_posix()
            if path.stat().st_size > self.storage.max_file_size:
                oversized.append(relative)
            if path.suffix == ".json":
                try:
                    with path.open("r", encoding="utf-8") as stream:
                        json.load(stream)
                except (OSError, UnicodeError, json.JSONDecodeError):
                    invalid_jsonl.append(relative)
            elif path.suffix == ".jsonl":
                try:
                    for _ in self.storage.iter_jsonl(relative):
                        pass
                except (OSError, UnicodeError, WOTDataStorageError):
                    invalid_jsonl.append(relative)
        return {"file_count": file_count, "oversized": oversized,
                "invalid_data_files": invalid_jsonl, "valid": not oversized and not invalid_jsonl}

    def close(self) -> list[str]:
        """Persist indexes after a batch; call once at orderly shutdown/checkpoint."""
        return self.save_indexes()

    def __enter__(self) -> "WOTDataV2Manager":
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        if exc_type is None:
            self.close()
