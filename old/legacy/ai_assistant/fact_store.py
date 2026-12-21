"""Generation-based, size-bounded JSONL storage for extracted knowledge facts."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
from pathlib import Path

FACT_SHARD_BYTES = 48_000_000
FACT_FILE_LIMIT = 99_000_000
_MANIFEST_VERSION = 1
_GENERATION = re.compile(r"^generation_(\d{6})$")


class FactStore:
    """Keep one active generation of fact shards and switch it atomically."""

    def __init__(self, root, max_file_bytes=FACT_FILE_LIMIT,
                 shard_bytes=FACT_SHARD_BYTES, max_shards=2):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.max_file_bytes = min(int(max_file_bytes), FACT_FILE_LIMIT)
        self.shard_bytes = min(int(shard_bytes), self.max_file_bytes)
        self.max_shards = max(1, min(int(max_shards), 2))
        if self.max_file_bytes <= 0 or self.shard_bytes <= 0:
            raise ValueError("Fact storage limits must be positive")
        self.manifest_path = self.root / "manifest.json"
        self.legacy_path = self.root.parent / "facts.jsonl"
        self.manifest = self._load_manifest()
        self._cleanup_orphans()

    @staticmethod
    def _valid_manifest(value):
        """Validate manifest metadata before using any generation paths."""
        if not isinstance(value, dict) or value.get("version") != _MANIFEST_VERSION:
            return False
        generation = value.get("generation")
        records = value.get("records")
        files = value.get("files")
        if (not isinstance(generation, int) or isinstance(generation, bool)
                or generation <= 0):
            return False
        if (not isinstance(records, int) or isinstance(records, bool)
                or records < 0 or not isinstance(files, list)):
            return False
        if not all(isinstance(name, str) and
                   re.fullmatch(r"facts_\d{6}\.jsonl", name) is not None
                   for name in files):
            return False
        if len(files) != len(set(files)) or len(files) > 2:
            return False
        # Published generations are either empty or contain records and at
        # least one segment. Reject internally contradictory manifests before
        # using their paths or cleaning up any other generation.
        if bool(files) != (records > 0):
            return False
        expected_names = ["facts_%06d.jsonl" % index
                          for index in range(1, len(files) + 1)]
        if files != expected_names:
            return False
        total_bytes = value.get("total_bytes")
        if total_bytes is not None:
            if (not isinstance(total_bytes, int) or isinstance(total_bytes, bool)
                    or total_bytes < 0 or bool(files) != (total_bytes > 0)):
                return False
        checksum = value.get("sha256")
        if (not isinstance(checksum, str)
                or re.fullmatch(r"[0-9a-f]{64}", checksum) is None):
            return False
        return True

    @classmethod
    def _generation_is_intact(cls, folder, manifest):
        """Check segment presence, declared size and checksum before recovery."""
        try:
            files = manifest["files"]
            paths = [folder / name for name in files]
            # Do not follow links out of the generation directory. Segment names
            # are validated, but a locally replaced symlink could still redirect
            # checksum verification and reads to unrelated files.
            if not all(path.is_file() and not path.is_symlink() for path in paths):
                return False
            declared_size = manifest.get("total_bytes")
            if declared_size is not None:
                actual_size = sum(path.stat().st_size for path in paths)
                if actual_size != declared_size:
                    return False
            return cls._hash_files(folder, files) == manifest["sha256"]
        except (KeyError, OSError, TypeError, ValueError):
            return False

    def _load_manifest(self):
        try:
            value = json.loads(self.manifest_path.read_text(encoding="utf-8"))
            if (self._valid_manifest(value)
                    and self._generation_is_intact(
                        self.root / ("generation_%06d" % value["generation"]), value)):
                return value
        except (OSError, ValueError, TypeError):
            pass
        # Recover the newest complete generation, not merely the newest
        # syntactically valid manifest. Keep all directories if none is intact.
        candidates = []
        for folder in self.root.glob("generation_*"):
            match = _GENERATION.match(folder.name)
            if not match:
                continue
            try:
                value = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
                if (self._valid_manifest(value)
                        and value["generation"] == int(match.group(1))
                        and self._generation_is_intact(folder, value)):
                    candidates.append(value)
            except (OSError, ValueError, TypeError):
                continue
        if candidates:
            return max(candidates, key=lambda item: item["generation"])
        return {"version": _MANIFEST_VERSION, "generation": 0,
                "files": [], "records": 0}

    def _cleanup_orphans(self):
        if not self.manifest["generation"]:
            return
        active = "generation_%06d" % self.manifest["generation"]
        for path in self.root.iterdir():
            if path.is_dir() and (_GENERATION.match(path.name) or path.name.startswith(".staging_")):
                if path.name != active:
                    shutil.rmtree(path, ignore_errors=True)

    def read_all(self):
        """Read active generation, or migrate-compatible legacy facts.jsonl."""
        paths = []
        if self.manifest["generation"]:
            generation = self.root / ("generation_%06d" % self.manifest["generation"])
            for name in self.manifest["files"]:
                path = generation / name
                if path.is_symlink() or not path.is_file():
                    raise RuntimeError("Fact segment missing or unsafe: %s" % path)
                paths.append(path)
        elif self.legacy_path.is_file():
            paths.append(self.legacy_path)
        if paths and self.manifest.get("sha256"):
            folder = paths[0].parent
            actual = self._hash_files(folder, [path.name for path in paths])
            if actual != self.manifest["sha256"]:
                raise RuntimeError("Fact generation checksum mismatch")
        rows = []
        for path in paths:
            with path.open("r", encoding="utf-8") as stream:
                for line in stream:
                    try:
                        item = json.loads(line)
                    except (ValueError, TypeError):
                        continue
                    if isinstance(item, dict):
                        rows.append(item)
        return rows

    def replace_all(self, facts):
        """Write a complete new generation, then atomically publish its manifest."""
        generation_number = int(self.manifest["generation"]) + 1
        generation_name = "generation_%06d" % generation_number
        staging = self.root / (".staging_%06d" % generation_number)
        destination = self.root / generation_name
        if staging.exists():
            shutil.rmtree(staging)
        staging.mkdir()
        files, total_bytes, count = [], 0, 0
        stream = None
        shard_number = 0
        shard_size = 0

        def open_shard():
            nonlocal stream, shard_number, shard_size
            if stream is not None:
                stream.flush()
                os.fsync(stream.fileno())
                stream.close()
            shard_number += 1
            if shard_number > self.max_shards:
                raise RuntimeError(
                    "Fact store capacity reached: %d segments x %d bytes. "
                    "Curate facts before replacing the active generation."
                    % (self.max_shards, self.shard_bytes)
                )
            name = "facts_%06d.jsonl" % shard_number
            files.append(name)
            stream = (staging / name).open("wb")
            shard_size = 0

        try:
            for fact in facts:
                payload = (json.dumps(fact, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
                if len(payload) > self.shard_bytes:
                    raise ValueError("Fact record exceeds the configured JSONL segment target")
                if stream is None or (shard_size and shard_size + len(payload) > self.shard_bytes):
                    open_shard()
                stream.write(payload)
                shard_size += len(payload)
                total_bytes += len(payload)
                count += 1
            if stream is not None:
                stream.flush()
                os.fsync(stream.fileno())
                stream.close()
                stream = None
            manifest = {
                "version": _MANIFEST_VERSION,
                "generation": generation_number,
                "files": files,
                "records": count,
                "total_bytes": total_bytes,
                "sha256": self._hash_files(staging, files),
            }
            generation_manifest = staging / "manifest.json"
            with generation_manifest.open("w", encoding="utf-8", newline="\n") as output:
                output.write(json.dumps(manifest, ensure_ascii=True, sort_keys=True,
                                        separators=(",", ":")) + "\n")
                output.flush()
                os.fsync(output.fileno())
            if destination.exists():
                shutil.rmtree(destination)
            os.replace(str(staging), str(destination))
            temp = self.manifest_path.with_suffix(".json.tmp")
            with temp.open("w", encoding="utf-8", newline="\n") as output:
                output.write(json.dumps(manifest, ensure_ascii=True, sort_keys=True,
                                        separators=(",", ":")) + "\n")
                output.flush()
                os.fsync(output.fileno())
            os.replace(str(temp), str(self.manifest_path))
            self.manifest = manifest
            if self.legacy_path.exists():
                self.legacy_path.unlink()
            self._cleanup_orphans()
            return manifest
        except Exception:
            if stream is not None:
                stream.close()
            shutil.rmtree(staging, ignore_errors=True)
            raise

    @staticmethod
    def _hash_files(folder, files):
        digest = hashlib.sha256()
        for name in files:
            with (folder / name).open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
        return digest.hexdigest()
