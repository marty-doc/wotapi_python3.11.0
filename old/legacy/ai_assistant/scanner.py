"""Serialized, bounded five-level research coordinator."""
from __future__ import annotations

import ast
import json
import threading
import time
from pathlib import Path

from .scan_state import (inventory_fingerprint, load_or_create_state,
                         save_state, record_failure, clear_failure, summarize_failures)

from .safety import get_scan_template, validate_template, evidence_id
from .discovery import rank_observed_modules, graph_summary
from .native_evidence import parse_native_probe
from .vfs_inventory import inventory_vfs
from .module_inventory import build_module_inventories, parse_builtin_module_names
from .import_discovery import build_import_source, parse_import_result, merge_candidate_names
from .repl_toolkit import capability_catalog, build_probe
from .research_loop import (
    MAX_MODULE_INSPECTIONS,
    build_batch_source,
    build_shallow_batch_source,
    choose_batch,
    parse_batch,
    parse_inventory_result,
    prioritize_modules,
)


MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN = 16


class ScanCancelled(Exception):
    """Raised at a REPL transaction boundary when the user stops a scan."""


class ScanCoordinator:
    def __init__(self, repl, store, log=print, catalog=None, source_resolver=None):
        self.repl, self.store, self.log = repl, store, log
        self.catalog = catalog
        self.source_resolver = source_resolver
        self._lock = threading.Lock()
        self._cancel_event = None
        self._memory_checkpoint = None
        self.diagnostics = None
        self.level_callback = None
        self._source_resolution_count = 0
        self._source_resolution_status = {}
        self._source_resolution_pending = {}
        self._source_resolution_omitted = {}
        # This is a capability plan only. The scanner still obtains all
        # research evidence from live REPL responses.
        self.toolkit_capabilities = capability_catalog()

    def get_toolkit_capabilities(self, level=None):
        """Return available REPL observation tools, optionally for one depth."""
        if level is None:
            return [dict(item) for item in self.toolkit_capabilities]
        try:
            level = int(level)
        except (TypeError, ValueError):
            raise ValueError("Invalid research level")
        return [dict(item) for item in self.toolkit_capabilities
                if item.get("level") == level]

    def build_toolkit_probe(self, probe_id, **params):
        """Build a reviewed REPL command; execution remains serialized by _execute."""
        return build_probe(probe_id, **params)

    def set_diagnostics(self, diagnostics):
        self.diagnostics = diagnostics

    def set_level_callback(self, callback):
        """Set an optional UI callback: callback(level_id, state, running)."""
        self.level_callback = callback

    def _notify_level(self, level_id, state, running=False):
        callback = self.level_callback
        if callback is None:
            return
        try:
            callback(level_id, state, running)
        except Exception as exc:
            self.log("LEVEL_PROGRESS_CALLBACK_WARNING: %s" % str(exc)[:240])

    def set_cancel_event(self, event):
        self._cancel_event = event

    def _check_cancel(self):
        if self._cancel_event is not None and self._cancel_event.is_set():
            raise ScanCancelled("Stopped by user at a safe REPL boundary")

    def _execute(self, level, source, label):
        self._check_cancel()
        started = time.monotonic()
        if self.diagnostics is not None:
            with self.diagnostics.stage("repl_probe", level=level, label=label,
                                        command_bytes=len(source.encode("utf-8"))):
                response = self.repl.request(source)
        else:
            response = self.repl.request(source)
        if not response or not response.strip() or response.strip() == "OK":
            raise RuntimeError(
                "%s: REPL вернул пустой stdout (возможен только fallback OK). "
                "Evidence не сохранён; сначала проверь протокол и захват stdout."
                % label
            )
        if self.diagnostics is not None:
            with self.diagnostics.stage("evidence_persist", level=level,
                                        response_bytes=len(response.encode("utf-8"))):
                self.store.add(evidence_id(level, source, response), level, source, response)
        else:
            self.store.add(evidence_id(level, source, response), level, source, response)
        self.log("%s: evidence saved (%.1f sec)" % (
            label, time.monotonic() - started
        ))
        return response

    def _save_resolved_python_source(self, module_name, symbol_name, filename, line_hint=None):
        """Resolve one symbol in memory; persist it with its module, not as a row."""
        if self.source_resolver is None or not isinstance(filename, str) or not filename:
            return
        result = self.source_resolver.resolve(filename, symbol_name, line_hint)
        status = result.get("status", "unknown")
        self._source_resolution_count += 1
        self._source_resolution_status[status] = self._source_resolution_status.get(status, 0) + 1
        bucket = self._source_resolution_pending.setdefault(module_name, [])
        # Keep source-reference matches bounded in memory; they are never persisted.
        # Omitted items are counted for diagnostics.
        if len(bucket) < 250:
            bucket.append({"symbol": symbol_name or "unknown", "result": result})
        else:
            self._source_resolution_omitted[module_name] = (
                self._source_resolution_omitted.get(module_name, 0) + 1
            )

    def _flush_python_source_evidence(self, module_name):
        """Discard source-derived hints after using them; they are not REPL evidence."""
        entries = self._source_resolution_pending.pop(module_name, [])
        omitted = self._source_resolution_omitted.pop(module_name, 0)
        if entries or omitted:
            statuses = {}
            for entry in entries:
                status = entry.get("result", {}).get("status", "unknown")
                statuses[status] = statuses.get(status, 0) + 1
            self.log("SOURCE REFERENCE HINTS: %s; in-memory matches=%d; omitted=%d; "
                     "statuses=%s; source text was not added to wotdata." % (
                         module_name, len(entries), omitted,
                         json.dumps(statuses, sort_keys=True)
                     ))

    def _save_python_source_evidence(self, row):
        """Resolve Python function co_filename values as temporary source hints only."""
        module_name = row.get("module", "")
        for detail in row.get("details", []):
            if not isinstance(detail, dict):
                continue
            if detail.get("kind") == "function":
                self._save_resolved_python_source(
                    module_name, detail.get("name"), detail.get("filename"),
                    detail.get("firstlineno"),
                )
            for member in detail.get("member_details", []):
                if isinstance(member, dict) and member.get("kind") == "function":
                    self._save_resolved_python_source(
                        module_name, "%s.%s" % (detail.get("name", "class"),
                                                member.get("name", "member")),
                        member.get("filename"), member.get("firstlineno"),
                    )
        self._flush_python_source_evidence(module_name)

    def _save_native_evidence(self, response):
        """Persist validated per-module rows alongside the original REPL transcript."""
        rows = parse_native_probe(response)
        for row in rows:
            source = "native-module:" + row["module"]
            import json
            payload = json.dumps(row, ensure_ascii=True, sort_keys=True)
            if self.diagnostics is not None:
                with self.diagnostics.stage("native_evidence_persist", module=row["module"]):
                    self.store.add(evidence_id("lvl2_native_engine", source, payload),
                                   "lvl2_native_engine", source, payload)
            else:
                self.store.add(evidence_id("lvl2_native_engine", source, payload),
                               "lvl2_native_engine", source, payload)
            for symbol in row.get("symbols", []):
                if symbol.get("filename"):
                    self._save_resolved_python_source(
                        row["module"], symbol.get("name"), symbol.get("filename"),
                        symbol.get("firstlineno"),
                    )
            for member in row.get("member_details", []):
                if member.get("filename"):
                    self._save_resolved_python_source(
                        row["module"], "%s.%s" % (member.get("owner", "class"),
                                                  member.get("name", "member")),
                        member.get("filename"), member.get("firstlineno"),
                    )
            self._flush_python_source_evidence(row["module"])
        if rows:
            self.log("lvl2: structured native metadata saved for %d modules." % len(rows))
        else:
            self.log("lvl2: no valid WOT_NATIVE_JSON marker; raw transcript retained.")
        return len(rows)

    def _run_vfs_inventory_if_available(self, response):
        """Start complete VFS path discovery only when passive lvl5 proves ResMgr loaded."""
        try:
            baseline = ast.literal_eval(response)
        except (ValueError, SyntaxError, TypeError):
            baseline = None
        if not isinstance(baseline, dict) or not baseline.get("resmgr_loaded"):
            self.log("VFS inventory skipped: passive lvl5 probe did not confirm an already-loaded ResMgr module.")
            return {"status": "not_started", "reason": "ResMgr not confirmed loaded"}
        self.log("VFS inventory: starting complete breadth-first path-only traversal; no leaf resource reads.")
        summary = inventory_vfs(
            self.repl, self.store, evidence_id,
            check_cancel=self._check_cancel, log=self.log,
        )
        summary_source = "vfs-inventory-summary"
        summary_payload = json.dumps(summary, ensure_ascii=True, sort_keys=True)
        self.store.add(evidence_id("lvl5_data_resources", summary_source, summary_payload),
                       "lvl5_data_resources", summary_source, summary_payload)
        return summary

    def scan_level(self, level_id):
        if not self._lock.acquire(False):
            raise RuntimeError("A scan is already active; REPL work is serialized")
        try:
            source = get_scan_template(level_id)
            validate_template(level_id, source)
            self.log("REPL: " + level_id + " — reviewed probe")
            if self.diagnostics is not None:
                with self.diagnostics.stage("scan_level", level=level_id):
                    response = self._execute(level_id, source, level_id)
            else:
                response = self._execute(level_id, source, level_id)
            native_rows = 0
            if level_id == "lvl2_native_engine":
                native_rows = self._save_native_evidence(response)
            if level_id == "lvl5_data_resources":
                summary = self._run_vfs_inventory_if_available(response)
                self.log("lvl5 VFS result: " + json.dumps(summary, ensure_ascii=True, sort_keys=True))
            response_bytes = len(response.encode("utf-8")) if isinstance(response, str) else 0
            # Never return the raw REPL transcript to the Tk log widget. Native
            # probes can legitimately return megabytes of symbol metadata.
            detail = " structured_modules=%d" % native_rows if level_id == "lvl2_native_engine" else ""
            return "%s: REPL evidence saved; response_bytes=%d%s." % (
                level_id, response_bytes, detail
            )
        except ScanCancelled:
            self.log("SCAN STOPPED: остановлено до следующей REPL-команды.")
            return "Остановлено пользователем."
        finally:
            self._lock.release()

    def _planner_if_available(self, ollama, model):
        if ollama is None:
            self.log("FULL SCAN: Ollama is not configured; deterministic module order is active.")
            return None
        try:
            rows = ollama.tags().get("models", [])
            names = set(
                row.get("name", "") for row in rows if isinstance(row, dict)
            )
            if model not in names:
                self.log(
                    "FULL SCAN: Ollama model %s is unavailable; deterministic "
                    "module order is active." % model
                )
                return None
            return ollama
        except Exception as exc:
            self.log(
                "FULL SCAN: Ollama preflight failed (%s); deterministic "
                "module order is active." % str(exc)
            )
            return None

    def _run_controlled_imports(self, candidates, max_imports, state_path, attempted_this_run=None):
        """Import validated candidates one at a time and checkpoint every result."""
        state = {"attempted": {}, "newly_loaded": []}
        if state_path is not None and state_path.exists():
            try:
                with state_path.open("r", encoding="utf-8") as stream:
                    saved = json.load(stream)
                if isinstance(saved, dict) and isinstance(saved.get("attempted"), dict):
                    state = saved
            except (OSError, ValueError, TypeError):
                self.log("IMPORT DISCOVERY: prior checkpoint unreadable; starting a clean import queue.")
        attempted = state.setdefault("attempted", {})
        newly_loaded = state.setdefault("newly_loaded", [])
        attempted_this_run = attempted_this_run if attempted_this_run is not None else set()
        queue = [
            name for name in merge_candidate_names(candidates)
            if name not in attempted_this_run and
            (name not in attempted or not isinstance(attempted[name], dict) or
             attempted[name].get("status") != "imported")
        ]
        try:
            requested_budget = int(max_imports or 0)
        except (TypeError, ValueError, OverflowError):
            requested_budget = 0
        # Zero means disabled, never unlimited. The caller also enforces a
        # cumulative per-FULL-SCAN ceiling across inventory refresh waves.
        budget = min(len(queue), max(0, min(MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN, requested_budget)))
        self.log("IMPORT DISCOVERY: %d candidates; %d already attempted; budget=%d."
                 % (len(queue), len(attempted), budget))
        imported = failed = 0
        attempted_names = []
        for index, name in enumerate(queue[:budget]):
            self._check_cancel()
            attempted_names.append(name)
            attempted_this_run.add(name)
            label = "controlled import %d/%d: %s" % (index + 1, min(len(queue), budget), name)
            try:
                response = self._execute(
                    "lvl4_python_client", build_import_source(name), label
                )
                row = parse_import_result(response, name)
            except ScanCancelled:
                raise
            except Exception as exc:
                row = {
                    "module": name, "status": "protocol_error",
                    "loaded": False, "error": str(exc)[:2000],
                    "newly_loaded": [], "method": "live-repl-single-module-import",
                }
            attempted[name] = row
            newly_loaded[:] = merge_candidate_names(newly_loaded, row.get("newly_loaded", []))
            if row.get("status") == "imported" and row.get("loaded"):
                imported += 1
            else:
                failed += 1
            payload = json.dumps(row, ensure_ascii=True, sort_keys=True)
            source = "controlled-import:" + name
            self.store.add(
                evidence_id("lvl4_python_client", source, payload),
                "lvl4_python_client", source, payload,
            )
            if state_path is not None:
                state_path.parent.mkdir(parents=True, exist_ok=True)
                temp = state_path.with_suffix(".json.tmp")
                with temp.open("w", encoding="utf-8") as stream:
                    json.dump(state, stream, ensure_ascii=True, sort_keys=True)
                    stream.flush()
                temp.replace(state_path)
            self.log("IMPORT DISCOVERY: %s status=%s%s" % (
                name, row.get("status"),
                (" error=" + row.get("error", "")[:180]) if row.get("error") else "",
            ))
        remaining = max(0, len(queue) - min(len(queue), budget))
        self.log("IMPORT DISCOVERY SUMMARY: imported=%d failed_or_unverified=%d remaining=%d newly_loaded=%d."
                 % (imported, failed, remaining, len(newly_loaded)))
        return {"attempted": len(attempted_names), "attempted_names": attempted_names,
                "imported": imported, "failed": failed, "remaining": remaining,
                "newly_loaded": list(newly_loaded)}

    def full_scan(self, ollama, model, max_passes=5, controlled_imports=False, max_controlled_imports=50, refresh_inventory=True):
        if not self._lock.acquire(False):
            raise RuntimeError("A scan is already active; REPL work is serialized")
        started = time.monotonic()
        result = {
            "status": "running",
            "levels_completed": [],
            "modules_total_observed": 0,
            "builtin_modules_total": 0,
            "loaded_modules_total": 0,
            "builtin_loaded_overlap": 0,
            "modules_discovered": 0,
            "modules_scheduled": 0,
            "modules_inspected": 0,
            "modules_unavailable": 0,
            "modules_not_loaded": 0,
            "modules_non_module": 0,
            "modules_missing_response": 0,
            "module_batches": 0,
            "modules_inventory_truncated": False,
            "uninspected_modules": 0,
            "errors": [],
        }
        try:
            # Full Scan is a deterministic REPL research pass. Ollama is reserved
            # for the separate, explicit post-scan analysis action.
            planner = None
            self.log("FULL SCAN: deterministic module order; Ollama planner disabled.")
            inventory_response = None
            runtime_response = None
            levels = (
                "lvl1_executable",
                "lvl2_native_engine",
                "lvl3_python_runtime",
                "lvl4_python_client",
                "lvl5_data_resources",
            )
            active_level = None
            for level in levels:
                self._check_cancel()
                active_level = level
                self._notify_level(level, "Выполняется", True)
                source = get_scan_template(level)
                validate_template(level, source)
                self.log("FULL SCAN: " + level)
                if self.diagnostics is not None:
                    with self.diagnostics.stage("scan_level", level=level):
                        response = self._execute(level, source, level)
                else:
                    response = self._execute(level, source, level)
                if level == "lvl2_native_engine":
                    self._save_native_evidence(response)
                if level == "lvl5_data_resources":
                    vfs_summary = self._run_vfs_inventory_if_available(response)
                    result["vfs_inventory"] = vfs_summary
                result["levels_completed"].append(level)
                self._notify_level(level, "Готово", False)
                active_level = None
                if level == "lvl3_python_runtime":
                    runtime_response = response
                if level == "lvl4_python_client":
                    inventory_response = response

            self._check_cancel()
            inventory = parse_inventory_result(inventory_response or "")
            try:
                builtin_names = parse_builtin_module_names(runtime_response or "")
            except ValueError:
                # Older bridge/test transcripts may expose the same inventory
                # in the lvl4 record. Prefer lvl3 when present; fall back only
                # to the explicit builtin_module_names field already returned.
                if not inventory.get("builtin_field_present", False):
                    raise
                builtin_names = inventory.get("builtin_names", [])
                if not isinstance(builtin_names, list):
                    raise
                self.log("FULL SCAN: builtin inventory recovered from lvl4 transcript.")
            module_inventories = build_module_inventories(builtin_names, inventory["names"])
            builtin_payload = json.dumps(module_inventories["builtin"], ensure_ascii=True, sort_keys=True)
            loaded_payload = json.dumps(module_inventories["loaded"], ensure_ascii=True, sort_keys=True)
            overlap_payload = json.dumps(module_inventories["overlap"], ensure_ascii=True, sort_keys=True)
            self.store.add(evidence_id("lvl2_native_engine", "sys.builtin_module_names", builtin_payload),
                           "lvl2_native_engine", "sys.builtin_module_names", builtin_payload)
            self.store.add(evidence_id("lvl3_python_runtime", "sys.modules", loaded_payload),
                           "lvl3_python_runtime", "sys.modules", loaded_payload)
            self.store.add(evidence_id("lvl3_python_runtime", "builtin-sys.modules-overlap", overlap_payload),
                           "lvl3_python_runtime", "builtin-sys.modules-overlap", overlap_payload)
            result["builtin_modules_total"] = len(module_inventories["builtin"]["modules"])
            result["sys_modules_total"] = len(module_inventories["loaded"]["modules"])
            result["builtin_loaded_overlap"] = len(module_inventories["overlap"]["modules"])
            self.log("FULL SCAN INVENTORY: sys.builtin_module_names=%d; sys.modules=%d; overlap=%d. Inventories remain separate; builtin does not by itself prove C++."
                     % (result["builtin_modules_total"], result["sys_modules_total"], result["builtin_loaded_overlap"]))
            loaded_names = inventory.get("names", [])
            result["loaded_modules_total"] = len(module_inventories["loaded"]["modules"])
            # The three canonical inventory records above are the sole durable
            # representations; do not append a second duplicate set.
            discovered = inventory.get("discovered_names", [])
            discovery_payload = {
                "source": "live-repl-import-discovery",
                "scope": "sys.path and paths of already-loaded packages",
                "loaded_count": inventory["total_count"],
                "candidate_count": inventory.get("discovered_total_count", 0),
                "candidates_returned": inventory.get("module_candidates_total_count", 0),
                "candidates_truncated": inventory.get("module_candidates_truncated", False),
                "candidate_names_truncated": inventory.get("discovery_truncated", False),
                "discovery_limits": "max 128 paths; 200 entries per path; 5000 candidate rows",
                "candidates": inventory.get("module_candidates", []),
                "candidate_names": discovered,
                "imports_performed": False,
                "runtime_verified": False,
            }
            discovery_source = "runtime-module-discovery"
            discovery_response = json.dumps(discovery_payload, ensure_ascii=True, sort_keys=True)
            self.store.add(evidence_id("lvl4_python_client", discovery_source, discovery_response),
                           "lvl4_python_client", discovery_source, discovery_response)
            result["modules_discovered_unloaded"] = len(set(discovered) - set(inventory["names"]))
            result["module_discovery_truncated"] = bool(inventory.get("discovery_truncated", False))
            result["module_candidates_truncated"] = bool(inventory.get("module_candidates_truncated", False))
            self.log("FULL SCAN: discovered %d unloaded candidates through bounded REPL inventory; truncated=%s; import policy=%s."
                     % (result["modules_discovered_unloaded"], result["module_discovery_truncated"], "enabled" if controlled_imports else "disabled"))
            store_root = getattr(self.store, "root", None)
            if controlled_imports:
                import_state_path = (Path(store_root) / "_index" / "import_discovery_state.json"
                                     if store_root is not None else None)
                attempted_this_run = set()
                unloaded_candidates = [
                    name for name in discovered
                    if name not in set(inventory.get("names", []))
                ]
                total_imported = total_failed = total_attempted = 0
                import_summaries = []
                while unloaded_candidates:
                    self._check_cancel()
                    remaining_import_budget = max(
                        0, min(MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN,
                               int(max_controlled_imports or 0)) - total_attempted
                    )
                    if remaining_import_budget <= 0:
                        self.log("IMPORT DISCOVERY: per-scan safety limit reached (%d); remaining candidates were recorded but not imported."
                                 % MAX_CONTROLLED_IMPORTS_PER_FULL_SCAN)
                        break
                    import_summary = self._run_controlled_imports(
                        unloaded_candidates, remaining_import_budget, import_state_path,
                        attempted_this_run=attempted_this_run,
                    )
                    import_summaries.append(import_summary)
                    total_imported += import_summary["imported"]
                    total_failed += import_summary["failed"]
                    total_attempted += import_summary["attempted"]
                    if not refresh_inventory or not import_summary["attempted"]:
                        break
                    self.log("IMPORT DISCOVERY: refreshing sys.modules and package paths.")
                    refreshed_response = self._execute(
                        "lvl4_python_client", get_scan_template("lvl4_python_client"),
                        "post-import runtime inventory refresh"
                    )
                    refreshed = parse_inventory_result(refreshed_response)
                    inventory["names"] = merge_candidate_names(
                        inventory.get("names", []), refreshed.get("names", [])
                    )
                    inventory["total_count"] = len(inventory["names"])
                    inventory["truncated"] = bool(
                        inventory.get("truncated") or refreshed.get("truncated")
                    )
                    discovered = merge_candidate_names(
                        discovered, refreshed.get("discovered_names", []),
                        refreshed.get("names", [])
                    )
                    unloaded_candidates = [
                        name for name in discovered
                        if name not in set(inventory["names"])
                        and name not in attempted_this_run
                    ]
                result["controlled_imports"] = {
                    "attempted": total_attempted, "imported": total_imported,
                    "failed": total_failed, "remaining": len(unloaded_candidates),
                    "attempted_candidates": sorted(attempted_this_run),
                    "newly_loaded": sorted(set(name for summary in import_summaries for name in summary.get("newly_loaded", []))),
                    "waves": len(import_summaries),
                }
                result["modules_discovered_unloaded"] = len(
                    set(discovered) - set(inventory["names"])
                )
                self.log("IMPORT DISCOVERY CLOSURE: attempted=%d imported=%d failed=%d remaining=%d waves=%d."
                         % (total_attempted, total_imported, total_failed,
                            result["modules_discovered_unloaded"], len(import_summaries)))
            result["modules_total_observed"] = inventory["total_count"]
            result["modules_inventory_truncated"] = inventory["truncated"]
            if controlled_imports and result.get("controlled_imports", {}).get("attempted"):
                refreshed_loaded = build_module_inventories(builtin_names, inventory["names"])
                refreshed_payload = json.dumps(refreshed_loaded["loaded"], ensure_ascii=True, sort_keys=True)
                self.store.add(
                    evidence_id("lvl3_python_runtime", "sys.modules-post-import", refreshed_payload),
                    "lvl3_python_runtime", "sys.modules-post-import", refreshed_payload,
                )
            ordered = rank_observed_modules(inventory["names"], self.catalog)
            graph = graph_summary(inventory["names"], self.catalog)
            self.log(
                "FULL SCAN: dependency graph coverage %.1f%% (%d/%d live modules); "
                "ranking remains constrained to sys.modules."
                % (graph["catalog_coverage"] * 100.0, graph["catalog_matches"], graph["observed_modules"])
            )
            if self.catalog is not None and self.catalog.available:
                summary = self.catalog.summary()
                self.log("FULL SCAN: static reference hints available: modules=%d; symbols=%d; "
                         "schemas=%d; enums=%d; descriptors=%d. These values are not "
                         "evidence and are not written to wotdata." % (
                             summary["module_count"], summary.get("symbol_count", 0),
                             summary.get("schema_count", 0), summary.get("enum_count", 0),
                             summary.get("descriptor_count", 0)))
            elif self.catalog is not None:
                self.log("FULL SCAN: source catalog unavailable: " + str(self.catalog.error))
            store_root = getattr(self.store, "root", None)
            state_path = (Path(store_root) / "_index" / "full_scan_state.json"
                          if store_root is not None else None)
            if state_path is not None:
                state = load_or_create_state(state_path, ordered)
            elif (self._memory_checkpoint is not None and
                  self._memory_checkpoint.get("inventory_fingerprint") == inventory_fingerprint(ordered)):
                state = self._memory_checkpoint
            else:
                state = {
                    "inventory_fingerprint": inventory_fingerprint(ordered),
                    "pending": list(ordered), "inspected": [], "unavailable": [],
                    "not_loaded": [], "completed": False,
                }
            # Persist truncation as part of the checkpoint before processing any
            # module. If the process is interrupted after a batch, the checkpoint
            # must not temporarily advertise a complete scan of a partial inventory.
            state["inventory_truncated"] = bool(inventory["truncated"])
            state["completed"] = (
                not state["pending"] and not state["unavailable"]
                and not state.get("not_loaded", []) and not state["inventory_truncated"]
            )
            pending = list(state["pending"])
            inspected = set(state["inspected"])
            unavailable = set(state["unavailable"])
            not_loaded = set(state.get("not_loaded", []))
            non_module = set(state.get("non_module", []))
            result["modules_inspected"] = len(inspected)
            result["modules_unavailable"] = len(unavailable)
            result["modules_not_loaded"] = len(not_loaded)
            result["modules_non_module"] = len(non_module)
            # A Full Scan click drains the entire pending inventory. Bounded
            # REPL batches and transaction-boundary cancellation protect the client.
            run_budget = len(pending)
            result["modules_discovered"] = len(ordered)
            result["modules_scheduled"] = run_budget
            self.log(
                "FULL SCAN: %d loaded module names observed; %d pending; "
                "%d inspected in previous passes; full pending inventory (%d modules)."
                % (inventory["total_count"], len(pending), len(inspected), run_budget)
            )
            processed_this_run = 0
            # Module selection is deterministic; no model/network round-trip
            # is allowed inside the REPL scan loop.

            while pending and processed_this_run < run_budget:
                self._check_cancel()
                candidates = pending
                batch = choose_batch(None, model, candidates, self.log, self.catalog)
                if not batch:
                    break
                batch_no = result["module_batches"] + 1
                self.log(
                    "FULL SCAN: REPL batch %d (%d modules)"
                    % (batch_no, len(batch))
                )

                def inspect_isolated(names):
                    """Retry failed batches by halves; one bad C-extension module must not abort Full Scan."""
                    self._check_cancel()
                    source = build_batch_source(names)
                    label = "module batch %d (%d modules)" % (batch_no, len(names))
                    try:
                        if self.diagnostics is not None:
                            with self.diagnostics.stage("module_batch", batch=batch_no,
                                                        module_count=len(names), label=label):
                                response = self._execute("lvl4_python_client", source, label)
                        else:
                            response = self._execute("lvl4_python_client", source, label)
                        parsed = parse_batch(response, names)
                        returned_names = set(row["module"] for row in parsed)
                        missing_names = [name for name in names if name not in returned_names]
                        if missing_names and len(names) > 1:
                            raise ValueError("REPL omitted module rows: " + ", ".join(missing_names))
                        if missing_names:
                            return parsed, {
                                name: "REPL returned no row for this module"
                                for name in missing_names
                            }
                        return parsed, {}
                    except ScanCancelled:
                        raise
                    except Exception as exc:
                        if len(names) > 1:
                            midpoint = max(1, len(names) // 2)
                            self.log("FULL SCAN: batch failed (%s); isolating %d modules into smaller REPL requests."
                                     % (str(exc)[:240], len(names)))
                            left_rows, left_errors = inspect_isolated(names[:midpoint])
                            right_rows, right_errors = inspect_isolated(names[midpoint:])
                            left_rows.extend(right_rows)
                            left_errors.update(right_errors)
                            return left_rows, left_errors
                        # Some WoT C-extension classes expose unusual descriptors
                        # that break deep member introspection. Retry the single module
                        # with a deliberately shallow, side-effect-free inventory.
                        try:
                            shallow_source = build_shallow_batch_source(names)
                            shallow_label = label + " shallow fallback"
                            if self.diagnostics is not None:
                                with self.diagnostics.stage("module_batch_shallow",
                                                            batch=batch_no, module=names[0]):
                                    shallow_response = self._execute(
                                        "lvl4_python_client", shallow_source, shallow_label
                                    )
                            else:
                                shallow_response = self._execute(
                                    "lvl4_python_client", shallow_source, shallow_label
                                )
                            shallow_rows = parse_batch(shallow_response, names)
                            for shallow_row in shallow_rows:
                                shallow_row["inspection_depth"] = "shallow"
                                shallow_row["inspection_warning"] = str(exc)[:500]
                            self.log("FULL SCAN: deep inspection failed for %s; shallow inventory saved."
                                     % names[0])
                            return shallow_rows, {}
                        except Exception as fallback_exc:
                            return [], {names[0]: str(fallback_exc)[:2000]}

                rows, isolated_errors = inspect_isolated(batch)
                for failed_name, failure_text in sorted(isolated_errors.items()):
                    rows.append({
                        "module": failed_name, "status": "inspection_error",
                        "count": 0, "symbols": [], "details": [],
                        "error": failure_text,
                    })
                    result["errors"].append("Module %s: %s" % (failed_name, failure_text[:300]))
                    self.log("FULL SCAN: module isolated as inspection_error: %s (%s)"
                             % (failed_name, failure_text[:240]))
                returned = set(row["module"] for row in rows)
                for row in rows:
                    row_source = "module-inspection:" + row["module"]
                    row_response = repr(row)
                    self.store.add(
                        evidence_id("lvl4_python_client", row_source, row_response),
                        "lvl4_python_client", row_source, row_response,
                    )
                    self._save_python_source_evidence(row)
                    if row["status"] == "ok":
                        inspected.add(row["module"])
                        unavailable.discard(row["module"])
                        not_loaded.discard(row["module"])
                        non_module.discard(row["module"])
                        clear_failure(state, row["module"])
                    elif row["status"] == "non_module":
                        # Names such as typing.io/typing.re can be attributes or
                        # bindings, not importable module objects. Record this
                        # explicit runtime fact separately from inspection errors.
                        inspected.discard(row["module"])
                        unavailable.discard(row["module"])
                        not_loaded.discard(row["module"])
                        non_module.add(row["module"])
                        clear_failure(state, row["module"])
                    elif row["status"] == "not_loaded":
                        # This is an observation about current runtime state, not
                        # a failed REPL transaction. Keep it separate and dormant
                        # instead of retrying it on every Full Scan click.
                        inspected.discard(row["module"])
                        unavailable.discard(row["module"])
                        not_loaded.add(row["module"])
                        non_module.discard(row["module"])
                        clear_failure(state, row["module"])
                    else:
                        inspected.discard(row["module"])
                        not_loaded.discard(row["module"])
                        non_module.discard(row["module"])
                        unavailable.add(row["module"])
                        record_failure(
                            state, row["module"],
                            row.get("error") or (
                                "REPL inspection status: %s" % row.get("status", "unknown")
                            ),
                            inspection_depth=row.get("inspection_depth", "deep"),
                        )
                missing = [name for name in batch if name not in returned]
                if missing:
                    result["modules_missing_response"] += len(missing)
                    result["errors"].append(
                        "No module row returned for: " + ", ".join(missing[:20])
                    )
                # Only names with an explicit row are resolved. Missing rows stay
                # checkpointed so a later pass can retry them instead of silently
                # counting a truncated/partial REPL response as inspected.
                pending = [name for name in pending if name not in returned]
                processed_this_run += len(batch)
                state["pending"] = pending
                state["inspected"] = sorted(inspected)
                state["unavailable"] = sorted(unavailable)
                state["not_loaded"] = sorted(not_loaded)
                state["non_module"] = sorted(non_module)
                if state_path is not None:
                    save_state(state_path, state)
                else:
                    self._memory_checkpoint = state
                result["module_batches"] = batch_no
                result["modules_inspected"] = len(inspected)
                result["modules_unavailable"] = len(unavailable)
                result["modules_not_loaded"] = len(not_loaded)
                result["modules_non_module"] = len(non_module)
                self.log(
                    "FULL SCAN_PROGRESS run=%d/%d cumulative_inspected=%d pending=%d unavailable=%d not_loaded=%d batch=%d"
                    % (processed_this_run, run_budget, len(inspected), len(pending),
                       len(unavailable), len(not_loaded), batch_no)
                )
                if missing:
                    self.log("FULL SCAN: stopping this pass; missing rows remain pending for retry.")
                    break

            result["uninspected_modules"] = (
                len(pending) + (inventory["total_count"] - len(inventory["names"]))
            )
            state["pending"] = pending
            state["inspected"] = sorted(inspected)
            state["unavailable"] = sorted(unavailable)
            state["not_loaded"] = sorted(not_loaded)
            # A not-loaded observation is not a successful inspection. Keep the
            # scan partial, but do not re-run those same names on every click.
            state["completed"] = (not pending and not unavailable and
                                  not not_loaded and not inventory["truncated"])
            if state_path is not None:
                save_state(state_path, state)
            else:
                self._memory_checkpoint = state
            result["elapsed_seconds"] = round(time.monotonic() - started, 1)
            result["failure_summary"] = summarize_failures(state)
            if result["failure_summary"]["total"]:
                self.log("FULL SCAN FAILURE SUMMARY: %s" % json.dumps(
                    result["failure_summary"], ensure_ascii=True, sort_keys=True
                ))
            vfs_summary = result.get("vfs_inventory", {})
            vfs_incomplete = (isinstance(vfs_summary, dict) and
                              "complete" in vfs_summary and
                              not bool(vfs_summary.get("complete")))
            if result["uninspected_modules"]:
                result["status"] = "bounded"
            elif result["errors"] or unavailable or not_loaded or vfs_incomplete:
                result["status"] = "partial"
            else:
                result["status"] = "complete"

            if self._source_resolution_count:
                self.log("SOURCE REFERENCE FINAL SUMMARY: resolved=%d statuses=%s" % (
                    self._source_resolution_count,
                    json.dumps(self._source_resolution_status, sort_keys=True),
                ))
            self.log(
                "FULL SCAN %s: this_run=%d/%d; cumulative_inspected=%d; "
                "unavailable=%d; not_loaded=%d; non_module=%d; pending=%d; batches=%d; %.1f sec"
                % (
                    result["status"], processed_this_run, run_budget,
                    result["modules_inspected"], result["modules_unavailable"],
                    result["modules_not_loaded"], result["modules_non_module"], result["uninspected_modules"], result["module_batches"],
                    result["elapsed_seconds"],
                )
            )
            return result
        except ScanCancelled as exc:
            if "active_level" in locals() and active_level:
                self._notify_level(active_level, "Остановлено", False)
            result["status"] = "stopped"
            result["elapsed_seconds"] = round(time.monotonic() - started, 1)
            if "pending" in locals() and "state" in locals():
                state["pending"] = pending
                state["inspected"] = sorted(inspected)
                state["unavailable"] = sorted(unavailable)
                state["not_loaded"] = sorted(not_loaded)
                state["non_module"] = sorted(non_module)
                state["completed"] = False
                if "state_path" in locals() and state_path is not None:
                    save_state(state_path, state)
                else:
                    self._memory_checkpoint = state
                result["modules_inspected"] = len(inspected)
                result["modules_unavailable"] = len(unavailable)
                result["modules_not_loaded"] = len(not_loaded)
                result["modules_non_module"] = len(non_module)
                result["uninspected_modules"] = len(pending)
            self.log("FULL SCAN STOPPED: checkpoint saved; inspected=%d pending=%d." %
                     (result["modules_inspected"], result["uninspected_modules"]))
            return result
        except Exception as exc:
            if "active_level" in locals() and active_level:
                self._notify_level(active_level, "Ошибка", False)
            result["status"] = "failed"
            result["errors"].append(str(exc))
            self.log("FULL SCAN FAILED: " + str(exc))
            raise
        finally:
            self._lock.release()

    def test_connection(self):
        basic = self.repl.test_connection()
        if "WOT_REPL_CONNECTION_OK" not in basic:
            raise RuntimeError("REPL stdout marker was not returned")
        source = build_batch_source(["sys"])
        response = self._execute(
            "lvl3_python_runtime", source, "REPL batch protocol probe"
        )
        rows = parse_batch(response, ["sys"])
        if len(rows) != 1 or rows[0]["status"] != "ok":
            raise RuntimeError(
                "REPL basic framing works, but the Python 2.7 batch JSON probe failed: "
                + repr(rows)
            )
        self.log(
            "REPL protocol verified: framed stdout, one-line Python batch and JSON marker."
        )
        return (
            "REPL готов: базовый обмен и batch JSON подтверждены; "
            "модуль sys доступен без вызова его функций."
        )
