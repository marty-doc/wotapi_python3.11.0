"""Disk-first WOTDATA storage primitives.

The implementation streams JSONL files and never loads the full knowledge
store into memory.
"""

import json
import os
import threading
from pathlib import Path


LEVELS = (
    "lvl1_architecture",
    "lvl2_components",
    "lvl3_packages",
    "lvl4_modules",
    "lvl5_types",
    "lvl6_members",
    "lvl7_objects",
    "lvl8_implementation",
)


class WOTDataTools:
    """Read and write the application's JSONL-based knowledge store."""

    def __init__(self, root):
        self.root = Path(root)
        self.lock = threading.RLock()
        self._group_counts_cache = {}

    def initialize(self):
        """Create the level directories and their lightweight indexes."""
        self.root.mkdir(parents=True, exist_ok=True)

        for level in LEVELS:
            level_dir = self.root / level
            level_dir.mkdir(parents=True, exist_ok=True)

            defaults = {
                "index.json": json.dumps(
                    {
                        "schema_version": 1,
                        "level": level,
                        "records": 0,
                        "shards": [],
                    },
                    indent=2,
                ) + "\n",
                "index.jsonl": "",
                "index.md": "# %s\n\nWOTDATA level index.\n" % level,
            }

            for name, value in defaults.items():
                path = level_dir / name
                if not path.exists():
                    path.write_text(value, encoding="utf-8")

        return list(LEVELS)

    def _level_dir(self, level):
        if level not in LEVELS:
            raise ValueError("Unknown WOTDATA level: %s" % level)
        return self.root / level

    @staticmethod
    def _shard_path(level_dir, shard):
        path = level_dir / shard
        if (
            path.parent != level_dir
            or path.name in ("", ".", "..", "index.jsonl")
            or path.suffix.lower() != ".jsonl"
        ):
            raise ValueError(
                "Shard must be a non-index JSONL file in its level directory"
            )
        return path

    def append_record(self, level, record, shard="records.jsonl"):
        """Append one JSON object and flush it to disk."""
        if not isinstance(record, dict):
            raise TypeError("WOTDATA records must be dictionaries")

        level_dir = self._level_dir(level)
        path = self._shard_path(level_dir, shard)
        line = json.dumps(
            record, ensure_ascii=False, separators=(",", ":")
        )

        with self.lock:
            level_dir.mkdir(parents=True, exist_ok=True)
            with path.open("a", encoding="utf-8") as stream:
                stream.write(line + "\n")
                stream.flush()
                os.fsync(stream.fileno())
            self._group_counts_cache.pop(level, None)

        return str(path)

    def read_page(
        self, level, shard="records.jsonl", offset=0, limit=100
    ):
        """Read a page of valid JSON records from a single shard."""
        if offset < 0 or limit < 1:
            raise ValueError("Invalid page request")

        level_dir = self._level_dir(level)
        path = self._shard_path(level_dir, shard)
        if not path.exists():
            return []

        records = []
        valid_index = 0

        with path.open(encoding="utf-8", errors="replace") as stream:
            for line in stream:
                if not line.strip():
                    continue

                try:
                    record = json.loads(line)
                except ValueError:
                    continue

                if not isinstance(record, dict):
                    continue
                if valid_index < offset:
                    valid_index += 1
                    continue

                records.append(record)
                valid_index += 1
                if len(records) >= limit:
                    break

        return records

    def counts(self):
        """Count valid dictionary records across all level shards."""
        return {
            level: sum(self.group_counts(level).values())
            for level in LEVELS
        }

    @staticmethod
    def _record_type(record):
        value = (
            record.get("type")
            or record.get("kind")
            or record.get("object_type")
            or record.get("category")
            or record.get("record_type")
            or ""
        )

        if not value:
            if record.get("is_class") or "class" in record:
                value = "Class"
            elif record.get("is_function") or "function" in record:
                value = "Function"
            elif record.get("is_module") or "module" in record:
                value = "Module"
            elif "method" in record:
                value = "Method"
            elif "attribute" in record:
                value = "Attribute"
            else:
                value = "Other"

        value = str(value).strip()
        return value[:1].upper() + value[1:] if value else "Other"

    def _iter_records(self, level):
        """Yield valid dictionary records from every JSONL shard."""
        level_dir = self._level_dir(level)
        if not level_dir.exists():
            return

        with self.lock:
            for path in sorted(level_dir.glob("*.jsonl")):
                if path.name == "index.jsonl":
                    continue

                with path.open(
                    encoding="utf-8", errors="replace"
                ) as stream:
                    for line in stream:
                        if not line.strip():
                            continue
                        try:
                            record = json.loads(line)
                        except ValueError:
                            continue
                        if isinstance(record, dict):
                            yield record

    def group_counts(self, level):
        """Return cached record totals grouped by their inferred type."""
        level_dir = self._level_dir(level)
        with self.lock:
            paths = sorted(
                path for path in level_dir.glob("*.jsonl")
                if path.name != "index.jsonl"
            )
            signature = tuple(
                (path.name, path.stat().st_size, path.stat().st_mtime_ns)
                for path in paths
            )
            cached = self._group_counts_cache.get(level)
            if cached is not None and cached[0] == signature:
                return dict(cached[1])

            result = {}
            for record in self._iter_records(level):
                kind = self._record_type(record)
                result[kind] = result.get(kind, 0) + 1

            self._group_counts_cache[level] = (signature, dict(result))
            return result

    def read_page_by_type_cursor(
        self, level, record_type, cursor=None, limit=100
    ):
        """Read filtered pages from byte offsets without rescanning rows."""
        if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
            raise ValueError("Page limit must be a positive integer")

        level_dir = self._level_dir(level)
        paths = sorted(
            path for path in level_dir.glob("*.jsonl")
            if path.name != "index.jsonl"
        )
        if cursor is None:
            names = [path.name for path in paths]
            shard_index = 0
            position = 0
        else:
            if not isinstance(cursor, dict):
                raise ValueError("Invalid page cursor")
            names = cursor.get("shards")
            shard_name = cursor.get("shard")
            position = cursor.get("position")
            if (
                not isinstance(names, list)
                or any(
                    not isinstance(name, str)
                    or Path(name).name != name
                    or name == "index.jsonl"
                    or not name.endswith(".jsonl")
                    for name in names
                )
                or shard_name not in names
            ):
                raise ValueError("Page cursor refers to invalid shards")
            if (
                not isinstance(position, int)
                or isinstance(position, bool)
                or position < 0
            ):
                raise ValueError("Invalid page cursor position")
            shard_index = names.index(shard_name)
            paths = [level_dir / name for name in names]
            if any(not path.is_file() for path in paths):
                raise ValueError("A shard from the page cursor is missing")

        records = []
        next_cursor = None
        with self.lock:
            for index in range(shard_index, len(paths)):
                path = paths[index]
                start = position if index == shard_index else 0
                with path.open("rb") as stream:
                    stream.seek(start)
                    while True:
                        line_start = stream.tell()
                        raw = stream.readline()
                        if not raw:
                            break
                        try:
                            record = json.loads(
                                raw.decode("utf-8", errors="replace")
                            )
                        except ValueError:
                            continue
                        if not isinstance(record, dict):
                            continue
                        if self._record_type(record) != record_type:
                            continue
                        if len(records) < limit:
                            records.append(record)
                            continue
                        next_cursor = {
                            "shards": names,
                            "shard": path.name,
                            "position": line_start,
                        }
                        return records, next_cursor
                position = 0
        return records, next_cursor

    def read_page_by_type(
        self, level, record_type, offset=0, limit=100
    ):
        """Read a page filtered by record type."""
        if offset < 0 or limit < 1:
            raise ValueError("Invalid page request")

        records = []
        skipped = 0

        for record in self._iter_records(level):
            if self._record_type(record) != record_type:
                continue
            if skipped < offset:
                skipped += 1
                continue

            records.append(record)
            if len(records) >= limit:
                break

        return records
