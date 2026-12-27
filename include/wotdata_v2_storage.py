"""Low-level, size-bounded JSON/JSONL storage for WOTDATA v2."""
from __future__ import annotations

import json
import os
import tempfile
import threading
from pathlib import Path
from typing import Any, Iterator

MAX_FILE_SIZE_BYTES = 99_000_000


class WOTDataStorageError(RuntimeError):
    """Raised when a WOTDATA file operation is unsafe or invalid."""


class WOTDataStorage:
    """Single-process writer for one WOTDATA root.

    The application must ensure that only one manager process writes a root.
    JSONL records are appended whole and are never split across shards.
    """

    def __init__(self, root: str | Path, max_file_size: int = MAX_FILE_SIZE_BYTES):
        self.root = Path(root).resolve()
        self.max_file_size = int(max_file_size)
        if self.max_file_size < 256 or self.max_file_size > MAX_FILE_SIZE_BYTES:
            raise ValueError("max_file_size must be between 256 and 99,000,000 bytes")
        self.root.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()\n        self._line_counts: dict[str, int] = {}

    def resolve(self, relative_path: str | Path) -> Path:
        rel = Path(relative_path)
        if rel.is_absolute() or any(part == ".." for part in rel.parts):
            raise WOTDataStorageError("Path must be relative and stay inside WOTDATA root")
        target = (self.root / rel).resolve()
        try:
            target.relative_to(self.root)
        except ValueError as exc:
            raise WOTDataStorageError("Path escapes WOTDATA root") from exc
        return target

    @staticmethod
    def _json_bytes(record: dict[str, Any]) -> bytes:
        if not isinstance(record, dict):
            raise TypeError("JSONL record must be a dictionary")
        return (json.dumps(record, ensure_ascii=False, sort_keys=True,
                            separators=(",", ":")) + "\n").encode("utf-8")

    def append_jsonl(self, directory: str | Path, prefix: str,
                     record: dict[str, Any]) -> tuple[str, int]:
        """Append one complete record; return (relative shard path, 1-based line)."""
        if not prefix or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-" for c in prefix):
            raise ValueError("prefix may contain only letters, digits, '_' and '-'")
        payload = self._json_bytes(record)
        if len(payload) > self.max_file_size:
            raise WOTDataStorageError("Single JSONL record exceeds maximum file size")
        rel_dir = Path(directory)
        with self._lock:
            folder = self.resolve(rel_dir)
            folder.mkdir(parents=True, exist_ok=True)
            shards = sorted(\n                folder.glob(f"{prefix}_*.jsonl"),\n                key=lambda item: int(item.stem.rsplit("_", 1)[1])\n            )
            target = shards[-1] if shards else folder / f"{prefix}_0001.jsonl"
            if target.exists() and target.stat().st_size + len(payload) > self.max_file_size:
                try:
                    number = int(target.stem.rsplit("_", 1)[1]) + 1
                except (IndexError, ValueError) as exc:
                    raise WOTDataStorageError(f"Invalid shard name: {target.name}") from exc
                target = folder / f"{prefix}_{number:04d}.jsonl"
                while target.exists():
                    number += 1
                    target = folder / f"{prefix}_{number:04d}.jsonl"
            previous_size = target.stat().st_size if target.exists() else 0
            relative_target = target.relative_to(self.root).as_posix()
            if relative_target not in self._line_counts:
                existing_lines = 0
                if previous_size:
                    with target.open("rb") as stream:
                        existing_lines = sum(1 for _ in stream)
                self._line_counts[relative_target] = existing_lines
            line_number = self._line_counts[relative_target] + 1
            with target.open("ab") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            self._line_counts[relative_target] = line_number
            if target.stat().st_size > self.max_file_size:
                raise WOTDataStorageError("Shard size limit exceeded after append")
            return target.relative_to(self.root).as_posix(), line_number

    def iter_jsonl(self, relative_path: str | Path) -> Iterator[tuple[int, dict[str, Any]]]:
        path = self.resolve(relative_path)
        if not path.exists():
            return
        if path.stat().st_size > self.max_file_size:
            raise WOTDataStorageError(f"File exceeds size limit: {relative_path}")
        with path.open("r", encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    value = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise WOTDataStorageError(
                        f"Invalid JSON at {relative_path}:{line_number}: {exc}"
                    ) from exc
                if not isinstance(value, dict):
                    raise WOTDataStorageError(
                        f"JSONL row must be an object at {relative_path}:{line_number}"
                    )
                yield line_number, value

    def write_json_atomic(self, relative_path: str | Path, value: Any) -> None:
        path = self.resolve(relative_path)
        payload = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        if len(payload) > self.max_file_size:
            raise WOTDataStorageError("JSON document exceeds maximum file size")
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._lock:
            fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=self.root.parent)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temp_name, path)
            except Exception:
                try:
                    os.unlink(temp_name)
                except OSError:
                    pass
                raise

    def read_json(self, relative_path: str | Path, default: Any = None) -> Any:
        path = self.resolve(relative_path)
        if not path.exists():
            return default
        if path.stat().st_size > self.max_file_size:
            raise WOTDataStorageError(f"File exceeds size limit: {relative_path}")
        with path.open("r", encoding="utf-8") as stream:
            return json.load(stream)

    def list_shards(self, directory: str | Path, prefix: str) -> list[str]:
        folder = self.resolve(directory)
        if not folder.exists():
            return []
        return [p.relative_to(self.root).as_posix()
                for p in sorted(folder.glob(f"{prefix}_*.jsonl"))]
