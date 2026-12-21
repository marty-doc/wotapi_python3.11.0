"""Disk-first WOTDATA storage primitives.

The implementation streams JSONL files and never loads the full knowledge
store into memory.
"""

import json
import os
import re
import threading
from pathlib import Path


MAX_FILE_BYTES = 99 * 1000 * 1000
ALLOWED_EXTENSIONS = ('.md', '.json', '.jsonl')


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
    def _data_path(level_dir, relative_path):
        """Resolve a supported path anywhere inside a level directory."""
        relative = Path(relative_path)
        if (
            relative.is_absolute()
            or not relative.parts
            or any(part in ("", ".", "..") for part in relative.parts)
            or relative.suffix.lower() not in ALLOWED_EXTENSIONS
            or relative.as_posix() == "index.jsonl"
        ):
            raise ValueError(
                "WOTDATA accepts only .md, .json and .jsonl paths "
                "inside a level"
            )
        path = level_dir / relative
        if not path.resolve().is_relative_to(level_dir.resolve()):
            raise ValueError("WOTDATA path escapes its level directory")
        return path

    @staticmethod
    def _numbered_sibling(path, number):
        """Return a numbered sibling, preserving an existing numeric suffix."""
        match = re.match(r"^(.*?)(\d+)$", path.stem)
        if match:
            stem = match.group(1)
            first = int(match.group(2))
        else:
            stem = path.stem
            first = 1
        name = "%s%d%s" % (stem, first + number - 1, path.suffix)
        return path.with_name(name)

    def _next_append_path(self, requested, incoming_size):
        """Select a shard with room, creating unlimited numbered siblings."""
        if incoming_size > MAX_FILE_BYTES:
            raise ValueError("A single WOTDATA write exceeds the 99 MB limit")
        if not requested.exists():
            return requested
        if requested.stat().st_size + incoming_size <= MAX_FILE_BYTES:
            return requested
        number = 2
        while True:
            candidate = self._numbered_sibling(requested, number)
            if not candidate.exists():
                return candidate
            if candidate.stat().st_size + incoming_size <= MAX_FILE_BYTES:
                return candidate
            number += 1

    def append_record(self, level, record, shard="records.jsonl"):
        """Append one JSON object, rotating before a shard exceeds 99 MB."""
        if not isinstance(record, dict):
            raise TypeError("WOTDATA records must be dictionaries")
        level_dir = self._level_dir(level)
        requested = self._data_path(level_dir, shard)
        if requested.suffix.lower() != ".jsonl":
            raise ValueError("append_record accepts only .jsonl files")
        line = json.dumps(
            record, ensure_ascii=False, separators=(",", ":")
        ) + "\n"
        encoded_size = len(line.encode("utf-8"))
        with self.lock:
            path = self._next_append_path(requested, encoded_size)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("ab") as stream:
                stream.write(line.encode("utf-8"))
                stream.flush()
                os.fsync(stream.fileno())
            self._group_counts_cache.pop(level, None)
        return str(path)

    def write_document(self, level, document, filename):
        """Write an immutable Markdown or JSON document to a numbered file."""
        level_dir = self._level_dir(level)
        requested = self._data_path(level_dir, filename)
        suffix = requested.suffix.lower()
        if suffix == ".json":
            payload = json.dumps(
                document, ensure_ascii=False, indent=2, sort_keys=True
            ) + "\n"
        elif suffix == ".md":
            if not isinstance(document, str):
                raise TypeError("Markdown documents must be strings")
            payload = document
        else:
            raise ValueError("write_document accepts only .md or .json")
        if len(payload.encode("utf-8")) > MAX_FILE_BYTES:
            raise ValueError("A single WOTDATA document exceeds 99 MB")
        with self.lock:
            number = 1
            while True:
                path = self._numbered_sibling(requested, number)
                if not path.exists():
                    break
                number += 1
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(payload.encode("utf-8"))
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
        path = self._data_path(level_dir, shard)
        if path.suffix.lower() != ".jsonl":
            raise ValueError("read_page accepts only .jsonl files")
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

    @staticmethod
    def _jsonl_paths(level_dir):
        """Find JSONL shards recursively, excluding only the level index."""
        return sorted(
            path for path in level_dir.rglob("*")
            if path.is_file()
            and not path.is_symlink()
            and path.suffix.lower() == ".jsonl"
            and path.relative_to(level_dir).as_posix() != "index.jsonl"
        )

    def _iter_records(self, level):
        """Yield valid dictionary records from every JSONL shard."""
        level_dir = self._level_dir(level)
        if not level_dir.exists():
            return

        with self.lock:
            for path in self._jsonl_paths(level_dir):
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
            paths = self._jsonl_paths(level_dir)
            signature = tuple(
                (
                    path.relative_to(level_dir).as_posix(),
                    path.stat().st_size,
                    path.stat().st_mtime_ns,
                )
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
        paths = self._jsonl_paths(level_dir)
        if cursor is None:
            names = [path.relative_to(level_dir).as_posix() for path in paths]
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
                    or Path(name).is_absolute()
                    or ".." in Path(name).parts
                    or Path(name).suffix.lower() != ".jsonl"
                    or Path(name).as_posix() != name
                    or Path(name).as_posix() == "index.jsonl"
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
            paths = [self._data_path(level_dir, name) for name in names]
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
                            "shard": path.relative_to(level_dir).as_posix(),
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
