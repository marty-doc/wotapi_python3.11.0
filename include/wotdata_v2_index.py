"""Rebuildable in-memory lookup indexes with bounded JSON snapshots."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

from .wotdata_v2_storage import WOTDataStorage


class WOTDataIndex:
    """Indexes record IDs and selected lookup fields; primary data stays in JSONL."""

    def __init__(self, storage: WOTDataStorage):
        self.storage = storage
        self.by_id: dict[str, tuple[str, int]] = {}
        self._record_meta: dict[str, dict[str, Any]] = {}
        self.by_name: dict[str, set[str]] = defaultdict(set)
        self.by_type: dict[str, set[str]] = defaultdict(set)
        self.by_entity: dict[str, set[str]] = defaultdict(set)
        self._dirty = False

    def add(self, record: dict[str, Any], path: str, line: int) -> None:
        record_id = record.get("id")
        if not isinstance(record_id, str) or not record_id:
            return
        self.by_id[record_id] = (path, line)
        self._record_meta[record_id] = {
            "name": record.get("qualified_name"),
            "kind": record.get("entity_type") or record.get("relation_type") or record.get("record_type"),
            "entity_id": record.get("entity_id"),
        }
        name = record.get("qualified_name")
        if isinstance(name, str) and name:
            self.by_name[name].add(record_id)
        kind = record.get("entity_type") or record.get("relation_type") or record.get("record_type")
        if isinstance(kind, str) and kind:
            self.by_type[kind].add(record_id)
        entity_id = record.get("entity_id")
        if isinstance(entity_id, str) and entity_id:
            self.by_entity[entity_id].add(record_id)
        self._dirty = True

    def locate(self, record_id: str) -> tuple[str, int] | None:
        return self.by_id.get(record_id)

    def find_name(self, qualified_name: str) -> list[str]:
        return sorted(self.by_name.get(qualified_name, ()))

    def find_type(self, entity_type: str) -> list[str]:
        return sorted(self.by_type.get(entity_type, ()))

    def find_evidence(self, entity_id: str) -> list[str]:
        return sorted(self.by_entity.get(entity_id, ()))

    def clear(self) -> None:
        self.by_id.clear()
        self._record_meta.clear()
        self.by_name.clear()
        self.by_type.clear()
        self.by_entity.clear()
        self._dirty = True

    def rebuild(self, collections: Iterable[tuple[str, str]]) -> int:
        """Rebuild from (directory, shard prefix) collections under data/."""
        self.clear()
        count = 0
        for directory, prefix in collections:
            for shard in self.storage.list_shards(directory, prefix):
                for line, record in self.storage.iter_jsonl(shard):
                    self.add(record, shard, line)
                    count += 1
        return count

    def save(self, directory: str = "indexes") -> list[str]:
        """Persist bounded JSON index parts; callers may save once per batch."""
        self.storage.resolve(directory).mkdir(parents=True, exist_ok=True)
        entries = sorted(
            ({
                "id": key, "path": value[0], "line": value[1],
                "name": self._record_meta.get(key, {}).get("name"),
                "kind": self._record_meta.get(key, {}).get("kind"),
                "entity_id": self._record_meta.get(key, {}).get("entity_id"),
            } for key, value in self.by_id.items()),
            key=lambda item: item["id"],
        )

        # Divide by exact serialized size using recursive bisection. This avoids
        # repeatedly serializing a growing list (quadratic behavior).
        parts: list[list[dict[str, Any]]] = []

        def split_part(items: list[dict[str, Any]]) -> None:
            payload = (json.dumps(
                {"schema_version": 1, "entries": items},
                ensure_ascii=False, sort_keys=True, indent=2
            ) + "\n").encode("utf-8")
            if len(payload) <= self.storage.max_file_size:
                parts.append(items)
                return
            if len(items) <= 1:
                raise ValueError("Single index entry exceeds file size limit")
            middle = len(items) // 2
            split_part(items[:middle])
            split_part(items[middle:])

        split_part(entries)
        written = []
        for number, part in enumerate(parts, 1):
            name = f"{directory}/entity_lookup_{number:04d}.json"
            self.storage.write_json_atomic(name, {"schema_version": 1, "entries": part})
            written.append(name)

        source_shards = []
        for base_name in ("data", "scan_runs"):
            base = self.storage.resolve(base_name)
            if not base.exists():
                continue
            for shard in sorted(base.rglob("*.jsonl")):
                source_shards.append({
                    "path": shard.relative_to(self.storage.root).as_posix(),
                    "size": shard.stat().st_size,
                })
        self.storage.write_json_atomic(
            f"{directory}/manifest.json",
            {"schema_version": 1, "index": "entity_lookup",
             "parts": written, "entry_count": len(entries),
             "source_shards": source_shards},
        )
        self._dirty = False
        return written

    def load(self, directory: str = "indexes") -> int:
        manifest = self.storage.read_json(f"{directory}/manifest.json")
        if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
            return 0
        expected = manifest.get("source_shards")
        if not isinstance(expected, list):
            return 0
        actual = []
        for base_name in ("data", "scan_runs"):
            base = self.storage.resolve(base_name)
            if base.exists():
                for shard in sorted(base.rglob("*.jsonl")):
                    actual.append({
                        "path": shard.relative_to(self.storage.root).as_posix(),
                        "size": shard.stat().st_size,
                    })
        if actual != expected:
            return 0
        self.clear()
        count = 0
        for part_name in manifest.get("parts", []):
            part = self.storage.read_json(part_name)
            if not isinstance(part, dict):
                continue
            for entry in part.get("entries", []):
                if not isinstance(entry, dict):
                    continue
                self.add(
                    {"id": entry.get("id"), "qualified_name": entry.get("name"),
                     "entity_type": entry.get("kind"), "entity_id": entry.get("entity_id")},
                    entry.get("path", ""), entry.get("line", 0)
                )
                count += 1
        if count != manifest.get("entry_count"):
            self.clear()
            return 0
        self._dirty = False
        return count
