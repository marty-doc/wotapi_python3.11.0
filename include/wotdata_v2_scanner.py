"""Single-writer bridge from the live REPL scanner into WOTDATA v2."""
from __future__ import annotations

import json
import uuid
from typing import Any

from .wotdata_schema import make_entity, make_evidence, utc_now


class WOTDataV2ScannerWriter:
    """Translate scanner observations into Entity + Evidence records.

    This object must live in the process that owns WOTDataV2Manager. Scanner
    workers call it through the data-manager IPC channel; they never write files.
    """

    SCANNER = {"name": "WoT Unified Scanner", "version": "3.0"}
    CHECKPOINT_CACHE_CHUNK_BYTES = 4_000_000

    def __init__(self, manager):
        self.manager = manager
        self._resume_cache: dict[str, dict[str, dict[str, dict[str, Any]]]] = {}

    CHECKPOINT_TYPES = (
        "ClassMemberPage", "GlobalContainerPage", "RuntimeComponentInventory",
        "LoadedModulePage", "Module", "Class", "LateImportModuleNamespacePage",
        "LateImportClassMemberPage", "TypeInventory", "ComponentTypes",
        "RuntimeObjectInventory", "ImplementationInventory",
    )

    @staticmethod
    def _checkpoint_path(level: str) -> str:
        return "scan_runs/resume_checkpoints/%s.json" % level

    @staticmethod
    def _checkpoint_dirty_path(level: str) -> str:
        return "scan_runs/resume_checkpoints/%s.dirty" % level

    def _format_resume_rows(self, latest):
        return {
            key: [
                {"qualified_name": row["qualified_name"], "data": row["data"],
                 "status": row["status"]}
                for row in rows.values()
            ]
            for key, rows in latest.items()
        }

    def _write_resume_cache(self, level, rows):
        """Write a small manifest plus bounded JSON chunks (never one giant file)."""
        generation = uuid.uuid4().hex
        folder = "scan_runs/resume_checkpoints"
        chunk_refs = []
        limit = self.CHECKPOINT_CACHE_CHUNK_BYTES
        for kind, values in rows.items():
            batch = {}
            batch_bytes = 0
            chunk_number = 0
            for key, row in values.items():
                encoded_size = len(json.dumps(
                    {key: row}, ensure_ascii=False, separators=(",", ":")
                ).encode("utf-8"))
                if batch and batch_bytes + encoded_size > limit:
                    relative = "%s/%s_%s_%s_%04d.json" % (
                        folder, level, generation, kind, chunk_number
                    )
                    self.manager.storage.write_json_atomic(relative, {
                        "schema_version": 1, "level": level,
                        "generation": generation, "kind": kind, "rows": batch,
                    })
                    chunk_refs.append({"kind": kind, "path": relative})
                    chunk_number += 1
                    batch = {}
                    batch_bytes = 0
                batch[key] = row
                batch_bytes += encoded_size
            if batch:
                relative = "%s/%s_%s_%s_%04d.json" % (
                    folder, level, generation, kind, chunk_number
                )
                self.manager.storage.write_json_atomic(relative, {
                    "schema_version": 1, "level": level,
                    "generation": generation, "kind": kind, "rows": batch,
                })
                chunk_refs.append({"kind": kind, "path": relative})
        self.manager.storage.write_json_atomic(self._checkpoint_path(level), {
            "schema_version": 2, "level": level, "complete": True,
            "generation": generation, "chunks": chunk_refs,
        })

    def read_resume_checkpoints(self, level: str) -> dict[str, list[dict[str, Any]]]:
        """Read sharded checkpoints; rebuild once for legacy databases."""
        if level in self._resume_cache:
            return self._format_resume_rows(self._resume_cache[level])

        path = self._checkpoint_path(level)
        dirty = self.manager.storage.resolve(self._checkpoint_dirty_path(level))
        cached = self.manager.storage.read_json(path)
        if (not dirty.exists() and isinstance(cached, dict)
                and cached.get("level") == level and cached.get("complete") is True):
            if cached.get("schema_version") == 1 and isinstance(cached.get("rows"), dict):
                rows = cached["rows"]
                self._resume_cache[level] = rows
                return self._format_resume_rows(rows)
            if cached.get("schema_version") == 2 and isinstance(cached.get("chunks"), list):
                rows = {kind: {} for kind in self.CHECKPOINT_TYPES}
                for chunk_ref in cached["chunks"]:
                    chunk = self.manager.storage.read_json(chunk_ref["path"])
                    if (not isinstance(chunk, dict)
                            or chunk.get("generation") != cached.get("generation")
                            or chunk.get("level") != level
                            or not isinstance(chunk.get("rows"), dict)):
                        raise RuntimeError("Invalid resume checkpoint chunk: %s" % chunk_ref.get("path"))
                    rows.setdefault(chunk_ref["kind"], {}).update(chunk["rows"])
                self._resume_cache[level] = rows
                return self._format_resume_rows(rows)

        latest = {kind: {} for kind in self.CHECKPOINT_TYPES}
        relevant_entities = {}
        for entity in self.manager.iter_level_records(level, "Entity"):
            metadata = entity.get("metadata") or {}
            if metadata.get("observation_type") in latest:
                relevant_entities[entity["id"]] = entity
        for evidence in self.manager.iter_level_records(level, "Evidence"):
            entity = relevant_entities.get(evidence.get("entity_id", ""))
            if entity is None:
                continue
            observation_type = (entity.get("metadata") or {}).get("observation_type")
            if observation_type not in latest:
                continue
            qualified_name = entity.get("qualified_name", "")
            previous = latest[observation_type].get(qualified_name)
            observed_at = evidence.get("observed_at", "")
            if previous is None or observed_at >= previous.get("_observed_at", ""):
                latest[observation_type][qualified_name] = {
                    "qualified_name": qualified_name,
                    "data": evidence.get("data") or {},
                    "status": evidence.get("status", "inspected"),
                    "_observed_at": observed_at,
                }
        self._resume_cache[level] = latest
        self._write_resume_cache(level, latest)
        if dirty.exists():
            dirty.unlink()
        return self._format_resume_rows(latest)

    def read_resume_checkpoint_type(self, level: str, checkpoint_type: str) -> list[dict[str, Any]]:
        """Read one checkpoint kind without materializing unrelated checkpoint chunks."""
        if checkpoint_type not in self.CHECKPOINT_TYPES:
            raise ValueError("Unsupported resume checkpoint type: %s" % checkpoint_type)
        cached_rows = self._resume_cache.get(level)
        if cached_rows is not None:
            rows = cached_rows.get(checkpoint_type, {})
            return [
                {"qualified_name": row["qualified_name"], "data": row["data"],
                 "status": row["status"]}
                for row in rows.values()
            ]

        path = self._checkpoint_path(level)
        dirty = self.manager.storage.resolve(self._checkpoint_dirty_path(level))
        manifest = self.manager.storage.read_json(path)
        if (not dirty.exists() and isinstance(manifest, dict)
                and manifest.get("level") == level
                and manifest.get("complete") is True):
            if manifest.get("schema_version") == 1:
                rows = (manifest.get("rows") or {}).get(checkpoint_type, {})
                if not isinstance(rows, dict):
                    raise RuntimeError("Invalid resume checkpoint rows: %s" % checkpoint_type)
                return [
                    {"qualified_name": row["qualified_name"], "data": row["data"],
                     "status": row["status"]}
                    for row in rows.values()
                ]
            if manifest.get("schema_version") == 2 and isinstance(manifest.get("chunks"), list):
                result = []
                generation = manifest.get("generation")
                for chunk_ref in manifest["chunks"]:
                    if not isinstance(chunk_ref, dict) or chunk_ref.get("kind") != checkpoint_type:
                        continue
                    chunk_path = chunk_ref.get("path")
                    if not isinstance(chunk_path, str):
                        raise RuntimeError("Invalid resume checkpoint chunk reference")
                    chunk = self.manager.storage.read_json(chunk_path)
                    if (not isinstance(chunk, dict)
                            or chunk.get("generation") != generation
                            or chunk.get("level") != level
                            or chunk.get("kind") != checkpoint_type
                            or not isinstance(chunk.get("rows"), dict)):
                        raise RuntimeError("Invalid resume checkpoint chunk: %s" % chunk_path)
                    for row in chunk["rows"].values():
                        result.append({
                            "qualified_name": row["qualified_name"],
                            "data": row["data"],
                            "status": row["status"],
                        })
                return result
        # A dirty or legacy cache must be rebuilt from primary records to avoid
        # returning stale resume state. This is the exceptional slow path.
        return self.read_resume_checkpoints(level).get(checkpoint_type, [])

    def _update_resume_cache(self, level, record_type, qualified_name, evidence):
        if record_type not in self.CHECKPOINT_TYPES:
            return
        cache_path = self.manager.storage.resolve(self._checkpoint_path(level))
        if level not in self._resume_cache:
            # A cache that exists but was not loaded must not be trusted after
            # an append; force a one-time rebuild on the next read.
            if cache_path.exists():
                self.manager.storage.write_json_atomic(
                    self._checkpoint_dirty_path(level), {"dirty": True})
            return
        row = {
            "qualified_name": str(qualified_name),
            "data": evidence.get("data") or {},
            "status": evidence.get("status", "inspected"),
            "_observed_at": evidence.get("observed_at", ""),
        }
        previous = self._resume_cache[level][record_type].get(str(qualified_name))
        if previous is None or row["_observed_at"] >= previous.get("_observed_at", ""):
            self._resume_cache[level][record_type][str(qualified_name)] = row
            self.manager.storage.write_json_atomic(
                self._checkpoint_dirty_path(level), {"dirty": True})

    def _flush_resume_cache(self, level):
        rows = self._resume_cache.get(level)
        if rows is None:
            return
        self._write_resume_cache(level, rows)
        dirty = self.manager.storage.resolve(self._checkpoint_dirty_path(level))
        if dirty.exists():
            dirty.unlink()

    def group_counts(self, level: str) -> dict[str, int]:
        """Return record-type counts for one level without retaining records."""
        counts: dict[str, int] = {}
        for record in self.manager.iter_records():
            if record.get("level") == level:
                kind = record.get("record_type", "Unknown")
                counts[kind] = counts.get(kind, 0) + 1
        return counts

    def read_page_by_type_cursor(self, level: str, record_type: str,
                                 cursor: int | None = None,
                                 limit: int = 100) -> tuple[list[dict[str, Any]], int | None]:
        """Stream one bounded level/type page; cursor is a matched-record offset."""
        if limit < 1 or limit > 5000:
            raise ValueError("Page limit must be between 1 and 5000")
        offset = int(cursor or 0)
        if offset < 0:
            raise ValueError("Page cursor cannot be negative")
        page: list[dict[str, Any]] = []
        matched = 0
        for record in self.manager.iter_records(record_type):
            if record.get("level") != level:
                continue
            if matched < offset:
                matched += 1
                continue
            if len(page) < limit + 1:
                page.append(record)
                matched += 1
            else:
                break
        has_more = len(page) > limit
        return page[:limit], (offset + limit if has_more else None)

    def read_progress(self) -> dict[str, Any] | None:
        """Read the scanner checkpoint stored inside the v2 database root."""
        value = self.manager.storage.read_json("scan_runs/progress.json")
        if value is None:
            return None
        if (not isinstance(value, dict) or value.get("schema_version") != 1
                or not isinstance(value.get("levels"), dict)):
            raise ValueError("Invalid WOTDATA v2 scanner progress document")
        return value

    def write_progress(self, value: dict[str, Any]) -> str:
        """Atomically checkpoint scanner progression without touching legacy WOTDATA."""
        if (not isinstance(value, dict) or value.get("schema_version") != 1
                or not isinstance(value.get("levels"), dict)):
            raise ValueError("Invalid WOTDATA v2 scanner progress document")
        self.manager.storage.write_json_atomic("scan_runs/progress.json", value)
        return "scan_runs/progress.json"

    def start_run(self, level: str, metadata: dict[str, Any] | None = None) -> dict[str, str]:
        started_at = utc_now()
        run_id = "scanrun:" + uuid.uuid4().hex
        record = {
            "schema_version": 1,
            "record_type": "ScanRun",
            "id": run_id + ":started",
            "scanner": dict(self.SCANNER),
            "level": level,
            "status": "running",
            "started_at": started_at,
            "finished_at": None,
            "statistics": {"phase": "started", **dict(metadata or {})},
        }
        self.manager.store_scan_run(record)
        return {"scan_run_id": run_id, "started_at": started_at}

    def finish_run(self, scan_run_id: str, level: str, started_at: str,
                   status: str, statistics: dict[str, Any] | None = None,
                   error: str | None = None) -> str:
        if status not in {"completed", "partial", "failed", "interrupted"}:
            raise ValueError("Invalid terminal scan status")
        record = {
            "schema_version": 1,
            "record_type": "ScanRun",
            "id": scan_run_id + ":finished",
            "scanner": dict(self.SCANNER),
            "level": level,
            "status": status,
            "started_at": started_at,
            "finished_at": utc_now(),
            "statistics": dict(statistics or {}),
        }
        if error:
            record["error"] = str(error)
        existing = self.manager.get_record(record["id"])
        if existing is not None:
            # First durable terminal event wins. This also makes restart
            # recovery safe if the event was appended before its checkpoint
            # pointer could be cleared.
            if existing.get("status") in {
                "completed", "partial", "failed", "interrupted"
            }:
                return record["id"]
            raise ValueError("ScanRun already has an invalid terminal record")
        self.manager.store_scan_run(record)
        self._flush_resume_cache(level)
        return record["id"]

    def store_observation(self, level: str, record_type: str,
                          qualified_name: str, operation: str,
                          data: dict[str, Any], status: str = "inspected",
                          scan_run_id: str | None = None,
                          source: dict[str, Any] | None = None) -> dict[str, str]:
        if not isinstance(data, dict):
            data = {"items": data}
        entity_type = "observation_" + "".join(
            char.lower() if char.isalnum() else "_"
            for char in str(record_type)
        ).strip("_")
        entity = make_entity(
            entity_type, qualified_name, level,
            name=str(qualified_name),
            metadata={"observation_type": str(record_type)},
        )
        # Entity IDs describe stable logical identity, not one scan event.
        # Reusing an entity on a later run must preserve its original timestamps
        # instead of attempting to append a timestamp-different duplicate.
        existing_entity = self.manager.get_record(entity["id"])
        if existing_entity is None:
            self.manager.store_entity(entity)
        else:
            stable_fields = (
                "schema_version", "record_type", "id", "entity_type",
                "qualified_name", "level", "name", "parent_id", "metadata",
            )
            if any(existing_entity.get(key) != entity.get(key)
                   for key in stable_fields):
                raise ValueError(
                    "Stable Entity identity has conflicting attributes: %s"
                    % entity["id"]
                )
            entity = existing_entity

        evidence_status = status if status in {
            "discovered", "inspected", "partial", "unavailable", "failed"
        } else "inspected"
        evidence_source = dict(source or {
            "kind": "live_repl",
            "runtime": "WoT Python 2.7",
            "operation": str(operation),
        })
        evidence_source.setdefault("operation", str(operation))
        evidence = make_evidence(
            entity_id=entity["id"],
            source=evidence_source,
            scanner=dict(self.SCANNER),
            level=level,
            data=dict(data),
            status=evidence_status,
            scan_run_id=scan_run_id,
            evidence_key="%s:%s:%s" % (
                operation, qualified_name, evidence_status),
        )
        # Evidence identity deliberately excludes observed_at. If the exact
        # same observation is emitted twice in one run (for example after a
        # retry at a page boundary), retain the first durable event.
        existing_evidence = self.manager.get_record(evidence["id"])
        if existing_evidence is None:
            self.manager.store_evidence(evidence)
        else:
            identity_fields = (
                "schema_version", "record_type", "id", "entity_id",
                "source", "scanner", "level", "status", "scan_run_id",
                "evidence_key", "data",
            )
            if any(existing_evidence.get(key) != evidence.get(key)
                   for key in identity_fields):
                raise ValueError(
                    "Evidence identity has conflicting content: %s"
                    % evidence["id"]
                )
            evidence = existing_evidence
        self._update_resume_cache(level, str(record_type), str(qualified_name), evidence)
        return {"entity_id": entity["id"], "evidence_id": evidence["id"]}
