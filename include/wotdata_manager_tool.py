"""Disk-first WOTDATA storage primitives.

The implementation streams JSONL files and never loads the full knowledge
store into memory.
"""

import json
import os
import re
import threading
import time
from pathlib import Path

from .wotdata_schema import (
    make_entity, make_evidence, make_relation,
    validate_entity, validate_evidence, validate_relation,
)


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

    def read_scan_state(self):
        """Read the persistent scanner progression manifest, if present."""
        path = self.root / "research_status.json"
        if not path.is_file() or path.is_symlink():
            return None
        with path.open("r", encoding="utf-8") as stream:
            state = json.load(stream)
        if not isinstance(state, dict) or state.get("schema_version") != 1:
            raise ValueError("Unsupported research_status.json schema")
        if not isinstance(state.get("levels"), dict):
            raise ValueError("Invalid research status levels")
        return state

    def write_scan_state(self, state):
        """Atomically replace the persistent scanner progression manifest."""
        if not isinstance(state, dict) or state.get("schema_version") != 1:
            raise ValueError("Invalid scanner state document")
        if not isinstance(state.get("levels"), dict):
            raise ValueError("Scanner state must contain a levels object")
        self.root.mkdir(parents=True, exist_ok=True)
        path = self.root / "research_status.json"
        temp = self.root / "research_status.json.tmp"
        with temp.open("w", encoding="utf-8", newline="\n") as stream:
            json.dump(state, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(str(temp), str(path))
        return str(path)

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

        status_path = self.root / "research_status.json"
        if not status_path.exists():
            # One-time migration: preserve previously collected, valid data.
            # Existing records cannot prove a perfect scan, but they are a
            # useful completion signal for installations predating this file.
            entries = {}
            prefix_open = True
            active_level = LEVELS[0]
            for index, level in enumerate(LEVELS):
                try:
                    record_count = sum(self.group_counts(level).values())
                except Exception:
                    record_count = 0
                complete = bool(prefix_open and record_count > 0)
                if complete:
                    state = "COMPLETE"
                    active_level = LEVELS[index + 1] if index + 1 < len(LEVELS) else None
                else:
                    if prefix_open:
                        active_level = level
                    prefix_open = False
                    state = "LOCKED"
                entries[level] = {
                    "status": state,
                    "records": record_count,
                    "completed_at": None,
                    "last_error": None,
                    "migration": "inferred_from_existing_valid_records" if complete else None,
                }
            if active_level is not None:
                entries[active_level]["status"] = "READY"
            initial = {
                "schema_version": 1,
                "active_level": active_level,
                "updated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "levels": entries,
            }
            self.write_scan_state(initial)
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

    def record_ids(self, level):
        """Return stable record identifiers from a level in one streaming pass."""
        return sorted(set(
            str(self._record_id(record))
            for record in self._iter_records(level)
            if self._record_id(record) is not None
        ))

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

    # ------------------------------------------------------------------

    # Full storage-management API
    # ------------------------------------------------------------------

    def close(self):
        """Release in-memory caches; persistent files remain untouched."""
        with self.lock:
            self._group_counts_cache.clear()
        return True

    def health(self):
        return {"root": str(self.root), "exists": self.root.exists(),
                "levels": list(LEVELS), "max_file_bytes": MAX_FILE_BYTES,
                "extensions": list(ALLOWED_EXTENSIONS)}

    def stats(self, level=None):
        """Return physical and logical storage statistics without loading files."""
        selected = [level] if level else list(LEVELS)
        result = {}
        for name in selected:
            folder = self._level_dir(name)
            files = []
            total_bytes = 0
            for path in folder.rglob("*") if folder.exists() else ():
                if path.is_symlink() or not path.is_file():
                    continue
                size = path.stat().st_size
                total_bytes += size
                files.append({"path": path.relative_to(folder).as_posix(),
                              "bytes": size, "extension": path.suffix.lower()})
            result[name] = {"records_by_type": self.group_counts(name),
                            "record_count": sum(self.group_counts(name).values()),
                            "file_count": len(files), "bytes": total_bytes,
                            "files": sorted(files, key=lambda item: item["path"])}
        return result

    def append_records(self, level, records, shard="records.jsonl"):
        """Append a batch while preserving the per-file size ceiling."""
        if not isinstance(records, (list, tuple)):
            raise TypeError("records must be a list or tuple")
        written = []
        for record in records:
            written.append(self.append_record(level, record, shard))
        return written

    def read_document(self, level, filename):
        """Read a JSON or Markdown document from within one level."""
        folder = self._level_dir(level)
        path = self._data_path(folder, filename)
        if path.suffix.lower() == ".jsonl":
            raise ValueError("Use read_page for JSONL data")
        if not path.is_file() or path.is_symlink():
            raise FileNotFoundError(str(path))
        content = path.read_text(encoding="utf-8")
        return json.loads(content) if path.suffix.lower() == ".json" else content

    def _record_locations(self, levels=None):
        selected = list(levels) if levels else list(LEVELS)
        for level in selected:
            folder = self._level_dir(level)
            for path in self._jsonl_paths(folder):
                with path.open("rb") as stream:
                    line_number = 0
                    while True:
                        offset = stream.tell()
                        raw = stream.readline()
                        if not raw:
                            break
                        line_number += 1
                        if not raw.strip():
                            continue
                        try:
                            record = json.loads(raw.decode("utf-8"))
                        except (ValueError, UnicodeDecodeError):
                            continue
                        if isinstance(record, dict):
                            yield level, path, offset, line_number, record

    @staticmethod
    def _record_id(record):
        return record.get("id") or record.get("record_id") or record.get("qualified_name")

    def search(self, query, levels=None, fields=None, limit=100,
               case_sensitive=False, exact=False):
        """Search JSONL records by text or selected fields, streaming results."""
        if not isinstance(query, str) or not query:
            raise ValueError("Search query must be a non-empty string")
        if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
            raise ValueError("limit must be a positive integer")
        needle = query if case_sensitive else query.lower()
        results = []
        for level, path, offset, line_number, record in self._record_locations(levels):
            candidates = []
            if fields:
                candidates = [record.get(field) for field in fields]
            else:
                candidates = list(record.values())
            matched = False
            for value in candidates:
                text = value if isinstance(value, str) else json.dumps(
                    value, ensure_ascii=True, default=repr)
                haystack = text if case_sensitive else text.lower()
                if (haystack == needle) if exact else (needle in haystack):
                    matched = True
                    break
            if matched:
                results.append({"level": level, "shard": path.relative_to(
                    self._level_dir(level)).as_posix(), "offset": offset,
                    "line": line_number, "id": self._record_id(record),
                    "record": record})
                if len(results) >= limit:
                    break
        return results

    def get_record(self, record_id, levels=None):
        """Find a record by stable id, record_id, or qualified_name."""
        for level, path, offset, line_number, record in self._record_locations(levels):
            if str(self._record_id(record)) == str(record_id):
                return {"level": level, "shard": path.relative_to(
                    self._level_dir(level)).as_posix(), "offset": offset,
                    "line": line_number, "record": record}
        return None

    def _rewrite_shard(self, level, relative_path, transform):
        folder = self._level_dir(level)
        path = self._data_path(folder, relative_path)
        if path.suffix.lower() != ".jsonl" or not path.is_file() or path.is_symlink():
            raise ValueError("Target must be an existing regular JSONL shard")
        temp = path.with_name(path.name + ".tmp")
        changed = 0
        try:
            with path.open("r", encoding="utf-8", errors="replace") as source:
                with temp.open("w", encoding="utf-8", newline="\n") as target:
                    for line in source:
                        if not line.strip():
                            continue
                        try:
                            record = json.loads(line)
                        except ValueError:
                            target.write(line)
                            continue
                        if not isinstance(record, dict):
                            target.write(line)
                            continue
                        replacement, did_change = transform(record)
                        if replacement is None:
                            changed += int(did_change)
                            continue
                        target.write(json.dumps(replacement, ensure_ascii=False,
                                                separators=(",", ":")) + "\n")
                        changed += int(did_change)
                    target.flush()
                    os.fsync(target.fileno())
            if temp.stat().st_size > MAX_FILE_BYTES:
                raise ValueError("Rewritten shard would exceed the 99 MB limit")
            os.replace(str(temp), str(path))
        except Exception:
            try:
                temp.unlink()
            except OSError:
                pass
            raise
        self._group_counts_cache.pop(level, None)
        return changed

    def update_record(self, record_id, updates, levels=None):
        """Merge fields into the first matching record using atomic replacement."""
        if not isinstance(updates, dict) or not updates:
            raise ValueError("updates must be a non-empty dictionary")
        location = self.get_record(record_id, levels)
        if location is None:
            return False

        def transform(record):
            if str(self._record_id(record)) != str(record_id):
                return record, False
            merged = dict(record)
            merged.update(updates)
            return merged, True
        changed = self._rewrite_shard(location["level"], location["shard"], transform)
        return bool(changed)

    def delete_record(self, record_id, levels=None, confirm=False):
        """Delete one matching record; explicit confirmation is mandatory."""
        if not confirm:
            raise ValueError("delete_record requires confirm=True")
        location = self.get_record(record_id, levels)
        if location is None:
            return False

        def transform(record):
            if str(self._record_id(record)) == str(record_id):
                return None, True
            return record, False
        return bool(self._rewrite_shard(location["level"], location["shard"], transform))

    def find_related(self, record_id, levels=None):
        """Find inbound/outbound links in scalar fields, lists, and explicit relation edges."""
        target = self.get_record(record_id, levels)
        if target is None:
            return {"target": None, "outbound": [], "inbound": []}
        record = target["record"]
        related_values = set()
        for key in ("parent_id", "module_id", "class_id", "owner_id"):
            if record.get(key) is not None:
                related_values.add(str(record[key]))
        for key in ("related_ids", "references", "dependencies", "children_ids"):
            value = record.get(key)
            if isinstance(value, (list, tuple, set)):
                related_values.update(str(item) for item in value)
            elif value is not None:
                related_values.add(str(value))
        explicit_edges = record.get("relations", [])
        if isinstance(explicit_edges, list):
            for edge in explicit_edges:
                if isinstance(edge, dict) and edge.get("target_id") is not None:
                    related_values.add(str(edge.get("target_id")))
        outbound = []
        inbound = []
        for level, path, offset, line_number, item in self._record_locations(levels):
            item_id = self._record_id(item)
            if str(item_id) in related_values:
                outbound.append({"level": level, "id": item_id, "record": item})
            refs = []
            for key in ("parent_id", "module_id", "class_id", "owner_id",
                        "related_ids", "references", "dependencies", "children_ids"):
                value = item.get(key)
                if isinstance(value, (list, tuple, set)):
                    refs.extend(str(x) for x in value)
                elif value is not None:
                    refs.append(str(value))
            edges = item.get("relations", [])
            if isinstance(edges, list):
                for edge in edges:
                    if isinstance(edge, dict) and edge.get("target_id") is not None:
                        refs.append(str(edge.get("target_id")))
            if str(record_id) in refs:
                inbound.append({"level": level, "id": item_id, "record": item})
        return {"target": target, "outbound": outbound, "inbound": inbound}

    def build_scan_record(self, record_type, qualified_name, level,
                          source=None, data=None, relations=None,
                          status="discovered"):
        """Create a consistent, stable record envelope for scanner discoveries."""
        self._level_dir(level)
        if not isinstance(record_type, str) or not record_type.strip():
            raise ValueError("record_type must be a non-empty string")
        if not isinstance(qualified_name, str) or not qualified_name.strip():
            raise ValueError("qualified_name must be a non-empty string")
        if source is not None and not isinstance(source, dict):
            raise TypeError("source must be a dictionary")
        if data is not None and not isinstance(data, dict):
            raise TypeError("data must be a dictionary")
        if relations is not None and not isinstance(relations, list):
            raise TypeError("relations must be a list")
        identity = record_type.strip().lower() + ":" + qualified_name.strip()
        return {
            "schema_version": 2,
            "id": identity,
            "record_type": record_type.strip(),
            "qualified_name": qualified_name.strip(),
            "status": status,
            "source": dict(source or {}),
            "data": dict(data or {}),
            "relations": list(relations or []),
        }

    def add_relation(self, source_id, target_id, relation,
                     metadata=None, levels=None):
        """Add a typed graph edge to a source record without duplicating it."""
        if not source_id or not target_id or not relation:
            raise ValueError("source_id, target_id and relation are required")
        source = self.get_record(source_id, levels)
        if source is None:
            raise KeyError("Source record not found: %s" % source_id)
        record = dict(source["record"])
        edges = list(record.get("relations") or [])
        edge = {"type": str(relation), "target_id": str(target_id)}
        if metadata:
            if not isinstance(metadata, dict):
                raise TypeError("metadata must be a dictionary")
            edge["metadata"] = dict(metadata)
        signature = (edge["type"], edge["target_id"])
        exists = False
        for current in edges:
            if isinstance(current, dict) and (
                    current.get("type"), str(current.get("target_id"))) == signature:
                exists = True
                break
        if exists:
            return False
        edges.append(edge)
        return self.update_record(source_id, {"relations": edges}, [source["level"]])

    def find_by_relation(self, record_id, relation=None, direction="both", levels=None):
        """Resolve typed graph edges in either direction."""
        if direction not in ("outbound", "inbound", "both"):
            raise ValueError("direction must be outbound, inbound or both")
        target = self.get_record(record_id, levels)
        if target is None:
            return {"target": None, "outbound": [], "inbound": []}
        outbound = []
        inbound = []
        target_record = target["record"]
        for edge in target_record.get("relations", []) or []:
            if not isinstance(edge, dict):
                continue
            if relation is not None and edge.get("type") != relation:
                continue
            outbound.append({"relation": edge.get("type"),
                             "target_id": edge.get("target_id"),
                             "metadata": edge.get("metadata")})
        if direction in ("inbound", "both"):
            for level, path, offset, line_number, record in self._record_locations(levels):
                for edge in record.get("relations", []) or []:
                    if not isinstance(edge, dict):
                        continue
                    if str(edge.get("target_id")) != str(record_id):
                        continue
                    if relation is not None and edge.get("type") != relation:
                        continue
                    inbound.append({"level": level, "source_id": self._record_id(record),
                                    "relation": edge.get("type"),
                                    "metadata": edge.get("metadata"),
                                    "record": record})
        if direction == "inbound":
            outbound = []
        elif direction == "outbound":
            inbound = []
        return {"target": target, "outbound": outbound, "inbound": inbound}

    def validate(self, level=None):
        """Check regular files, extensions, JSON syntax, and shard-size limits."""
        selected = [level] if level else list(LEVELS)
        report = {"ok": True, "levels": {}, "errors": [], "warnings": []}
        for name in selected:
            folder = self._level_dir(name)
            level_report = {"files": 0, "records": 0, "bytes": 0,
                            "invalid_json_lines": 0, "oversized_files": []}
            for path in folder.rglob("*") if folder.exists() else ():
                if path.is_symlink():
                    report["warnings"].append("Skipped symlink: %s" % path)
                    continue
                if not path.is_file():
                    continue
                level_report["files"] += 1
                size = path.stat().st_size
                level_report["bytes"] += size
                if size > MAX_FILE_BYTES:
                    level_report["oversized_files"].append(str(path))
                    report["ok"] = False
                if path.suffix.lower() == ".json":
                    try:
                        json.loads(path.read_text(encoding="utf-8"))
                    except Exception as exc:
                        report["errors"].append("%s: %s" % (path, exc))
                elif path.suffix.lower() == ".jsonl" and path.name != "index.jsonl":
                    with path.open("r", encoding="utf-8", errors="replace") as stream:
                        for number, line in enumerate(stream, 1):
                            if not line.strip():
                                continue
                            try:
                                json.loads(line)
                                level_report["records"] += 1
                            except ValueError:
                                level_report["invalid_json_lines"] += 1
                                report["errors"].append(
                                    "%s:%d: invalid JSON" % (path, number))
            if level_report["invalid_json_lines"] or level_report["oversized_files"]:
                report["ok"] = False
            report["levels"][name] = level_report
        if report["errors"]:
            report["ok"] = False
        return report

    def rebuild_indexes(self, level=None):
        """Rebuild compact index metadata and type totals from source shards."""
        selected = [level] if level else list(LEVELS)
        rebuilt = {}
        for name in selected:
            folder = self._level_dir(name)
            counts = self.group_counts(name)
            paths = self._jsonl_paths(folder)
            records = sum(counts.values())
            shards = [{"path": path.relative_to(folder).as_posix(),
                       "bytes": path.stat().st_size}
                      for path in paths]
            metadata = {"schema_version": 1, "level": name,
                        "records": records, "types": counts, "shards": shards}
            temp = folder / "index.json.tmp"
            with temp.open("w", encoding="utf-8") as stream:
                json.dump(metadata, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(str(temp), str(folder / "index.json"))
            md = ["# %s" % name, "", "Records: %d" % records, "",
                  "| Type | Count |", "|---|---:|"]
            md.extend("| %s | %d |" % (kind, count)
                      for kind, count in sorted(counts.items()))
            md_temp = folder / "index.md.tmp"
            md_temp.write_text("\n".join(md) + "\n", encoding="utf-8")
            os.replace(str(md_temp), str(folder / "index.md"))
            rebuilt[name] = metadata
        return rebuilt

    def export_jsonl(self, destination, levels=None):
        """Stream selected levels into one UTF-8 JSONL export file."""
        target = Path(destination)
        target.parent.mkdir(parents=True, exist_ok=True)
        temp = target.with_name(target.name + ".tmp")
        count = 0
        try:
            with temp.open("w", encoding="utf-8", newline="\n") as stream:
                for level, path, offset, line_number, record in self._record_locations(levels):
                    envelope = {"_wotdata_level": level, "record": record}
                    stream.write(json.dumps(envelope, ensure_ascii=False) + "\n")
                    count += 1
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(str(temp), str(target))
        except Exception:
            try:
                temp.unlink()
            except OSError:
                pass
            raise
        return {"path": str(target), "records": count, "bytes": target.stat().st_size}

    def import_jsonl(self, source, level, shard="records.jsonl"):
        """Import JSONL records into a selected level; invalid lines are reported."""
        source_path = Path(source)
        if not source_path.is_file():
            raise FileNotFoundError(str(source_path))
        imported = 0
        errors = []
        with source_path.open("r", encoding="utf-8", errors="replace") as stream:
            for number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                    if not isinstance(record, dict):
                        raise ValueError("record is not an object")
                    if "_wotdata_level" in record and "record" in record:
                        record = record["record"]
                    self.append_record(level, record, shard)
                    imported += 1
                except Exception as exc:
                    errors.append({"line": number, "error": repr(exc)})
        return {"imported": imported, "errors": errors}

    def upsert_record(self, level, record, shard="records.jsonl", id_field="id"):
        """Insert or replace a record by its stable identifier."""
        if not isinstance(record, dict):
            raise TypeError("record must be a dictionary")
        record_id = record.get(id_field) or self._record_id(record)
        if record_id is None:
            raise ValueError("upsert requires a stable id or qualified_name")
        current = self.get_record(record_id, [level])
        if current is None:
            return {"operation": "insert", "path": self.append_record(level, record, shard)}
        changed = self.update_record(record_id, record, [level])
        return {"operation": "update", "changed": changed,
                "location": current}

    def find_duplicates(self, levels=None, key_fields=None, limit=1000):
        """Find duplicate records by stable identity or selected field tuple."""
        fields = tuple(key_fields or ())
        seen = {}
        duplicates = []
        for level, path, offset, line_number, record in self._record_locations(levels):
            if fields:
                identity_values = tuple((field, record.get(field)) for field in fields)
            else:
                primary = (record.get("id") or record.get("record_id")
                           or record.get("qualified_name"))
                identity_values = (("identity", primary),)
            if not any(value is not None for field, value in identity_values):
                continue
            identity = tuple(
                (field, json.dumps(value, ensure_ascii=True, sort_keys=True))
                for field, value in identity_values
            )
            previous = seen.get(identity)
            current = {"level": level, "shard": path.relative_to(
                self._level_dir(level)).as_posix(), "line": line_number,
                "record": record}
            if previous is not None:
                duplicates.append({"first": previous, "duplicate": current})
                if len(duplicates) >= limit:
                    break
            else:
                seen[identity] = current
        return duplicates

    def remove_document(self, level, filename, confirm=False):
        """Remove one regular data document; explicit confirmation is required."""
        if not confirm:
            raise ValueError("remove_document requires confirm=True")
        folder = self._level_dir(level)
        path = self._data_path(folder, filename)
        if path.name in ("index.json", "index.md", "index.jsonl"):
            raise ValueError("Managed index files cannot be removed directly")
        if not path.is_file() or path.is_symlink():
            return False
        path.unlink()
        self._group_counts_cache.pop(level, None)
        return True

    # ------------------------------------------------------------------
    # Source-aware WOTDATA records (schema v1)
    # ------------------------------------------------------------------

    def build_entity(self, entity_type, qualified_name, level, **kwargs):
        self._level_dir(level)
        return make_entity(entity_type, qualified_name, level, **kwargs)

    def build_evidence(self, entity_id, source, scanner, level, **kwargs):
        self._level_dir(level)
        return make_evidence(entity_id, source, scanner, level, **kwargs)

    def build_relation(self, source_entity_id, target_entity_id,
                       relation_type, level, **kwargs):
        self._level_dir(level)
        return make_relation(source_entity_id, target_entity_id,
                             relation_type, level, **kwargs)

    def store_entity(self, record):
        validate_entity(record)
        level = record["level"]
        self._level_dir(level)
        return self.upsert_record(level, record, "entities.jsonl")

    def store_evidence(self, record):
        validate_evidence(record)
        level = record["level"]
        self._level_dir(level)
        return self.upsert_record(level, record, "evidence.jsonl")

    def store_relation(self, record):
        validate_relation(record)
        level = record["level"]
        self._level_dir(level)
        current = self.get_record(record["id"], [level])
        if current is None:
            return {"operation": "insert",
                    "path": self.append_record(level, record, "relations.jsonl")}
        previous = current["record"]
        merged = dict(previous)
        evidence_ids = set(previous.get("evidence_ids", []))
        evidence_ids.update(record.get("evidence_ids", []))
        merged["evidence_ids"] = sorted(evidence_ids)
        metadata = dict(previous.get("metadata", {}))
        metadata.update(record.get("metadata", {}))
        merged["metadata"] = metadata
        changed = self.update_record(record["id"], merged, [level])
        return {"operation": "update", "changed": changed, "location": current}
