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
        if path.parent != level_dir or path.name in ("", ".", ".."):
            raise ValueError("Shard must be a file in its level directory")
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
        """Count non-empty JSONL records without retaining file contents."""
        result = {}

        for level in LEVELS:
            level_dir = self.root / level
            total = 0

            if level_dir.exists():
                for path in level_dir.glob("*.jsonl"):
                    if path.name == "index.jsonl":
                        continue
                    with path.open(
                        encoding="utf-8", errors="replace"
                    ) as stream:
                        total += sum(
                            1 for line in stream if line.strip()
                        )

            result[level] = total

        return result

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
        """Return record totals grouped by their inferred type."""
        result = {}

        for record in self._iter_records(level):
            kind = self._record_type(record)
            result[kind] = result.get(kind, 0) + 1

        return result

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
