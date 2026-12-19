"""Serialized, bounded five-level research coordinator."""
from __future__ import annotations

import json
import threading
import time
from pathlib import Path

from .scan_state import inventory_fingerprint, load_or_create_state, save_state

from .safety import get_scan_template, validate_template, evidence_id
from .discovery import rank_observed_modules, graph_summary
from .native_evidence import parse_native_probe
from .module_inventory import build_module_inventories, parse_builtin_module_names
from .research_loop import (
    MAX_MODULE_INSPECTIONS,
    build_batch_source,
    choose_batch,
    parse_batch,
    parse_inventory_result,
    prioritize_modules,
)


class ScanCoordinator:
    def __init__(self, repl, store, log=print, catalog=None, source_resolver=None):
        self.repl, self.store, self.log = repl, store, log
        self.catalog = catalog
        self.source_resolver = source_resolver
        self._lock = threading.Lock()
        self._memory_checkpoint = None
        self.diagnostics = None

    def set_diagnostics(self, diagnostics):
        self.diagnostics = diagnostics

    def _execute(self, level, source, label):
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
        if self.source_resolver is None or not isinstance(filename, str) or not filename:
            return
        import json
        result = self.source_resolver.resolve(filename, symbol_name, line_hint)
        payload = json.dumps(result, ensure_ascii=True, sort_keys=True)
        source = "python-source:%s.%s" % (module_name, symbol_name or "unknown")
        self.store.add(
            evidence_id("lvl4_python_client", source, payload),
            "lvl4_python_client", source, payload,
        )
        if result.get("status") == "matched":
            self.log("SOURCE REFERENCE: %s.%s -> %s (%s)" % (
                module_name, symbol_name, result.get("path"),
                "definition found" if result.get("definition_found") else "symbol definition not found",
            ))
        else:
            self.log("SOURCE REFERENCE: %s.%s -> %s (%s)" % (
                module_name, symbol_name, result.get("status"),
                result.get("runtime_filename", filename),
            ))

    def _save_python_source_evidence(self, row):
        """Resolve Python function co_filename values against local reference sources."""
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
        if rows:
            self.log("lvl2: structured native metadata saved for %d modules." % len(rows))
        else:
            self.log("lvl2: no valid WOT_NATIVE_JSON marker; raw transcript retained.")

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
            if level_id == "lvl2_native_engine":
                self._save_native_evidence(response)
            if level_id == "lvl5_data_resources":
                self.log("lvl5 scope: metadata-only readiness probe; VFS traversal and resource enumeration are not implemented.")
            return response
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

    def full_scan(self, ollama, model, max_passes=5):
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
            "modules_missing_response": 0,
            "module_batches": 0,
            "modules_inventory_truncated": False,
            "uninspected_modules": 0,
            "errors": [],
        }
        try:
            planner = self._planner_if_available(ollama, model)
            inventory_response = None
            runtime_response = None
            levels = (
                "lvl1_executable",
                "lvl2_native_engine",
                "lvl3_python_runtime",
                "lvl4_python_client",
                "lvl5_data_resources",
            )
            for level in levels:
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
                    self.log("lvl5 scope: metadata-only readiness probe; VFS traversal and resource enumeration are not implemented.")
                result["levels_completed"].append(level)
                if level == "lvl3_python_runtime":
                    runtime_response = response
                if level == "lvl4_python_client":
                    inventory_response = response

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
            builtin_names = inventory.get("builtin_names", [])
            loaded_names = inventory.get("names", [])
            overlap_names = sorted(set(builtin_names).intersection(set(loaded_names)))
            # Keep both runtime sources distinct; builtin membership alone does
            # not prove that a module is implemented in C++.
            inventories = (
                ("builtin_module_names", "lvl2_native_engine", builtin_names, "sys.builtin_module_names"),
                ("sys_modules", "lvl3_python_runtime", loaded_names, "sys.modules"),
                ("builtin_loaded_overlap", "lvl3_python_runtime", overlap_names,
                 "intersection(sys.builtin_module_names, sys.modules)"),
            )
            for inventory_name, inventory_level, names, source_name in inventories:
                payload = json.dumps({
                    "inventory": inventory_name, "source": source_name,
                    "names": names, "count": len(names), "imports_performed": False,
                    "native_implementation_confirmed": False if inventory_name == "builtin_module_names" else None,
                }, ensure_ascii=True, sort_keys=True)
                evidence_source = "module-inventory:" + inventory_name
                self.store.add(evidence_id(inventory_level, evidence_source, payload),
                               inventory_level, evidence_source, payload)
            result["builtin_modules_total"] = inventory.get("builtin_total_count", len(builtin_names))
            result["loaded_modules_total"] = inventory.get("total_count", len(loaded_names))
            result["builtin_loaded_overlap"] = len(overlap_names)
            self.log("FULL SCAN INVENTORIES: builtin=%d; loaded=%d; overlap=%d. "
                     "Lists are separate; no imports performed."
                     % (result["builtin_modules_total"], result["loaded_modules_total"],
                        result["builtin_loaded_overlap"]))
            discovered = inventory.get("discovered_names", [])
            discovery_payload = {
                "source": "live-repl-import-discovery",
                "scope": "sys.path and paths of already-loaded packages",
                "loaded_count": inventory["total_count"],
                "candidate_count": inventory.get("discovered_total_count", 0),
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
            self.log("FULL SCAN: discovered %d unloaded candidates through REPL; recorded as unverified without importing."
                     % result["modules_discovered_unloaded"])
            result["modules_total_observed"] = inventory["total_count"]
            result["modules_inventory_truncated"] = inventory["truncated"]
            ordered = rank_observed_modules(inventory["names"], self.catalog)
            graph = graph_summary(inventory["names"], self.catalog)
            self.log(
                "FULL SCAN: dependency graph coverage %.1f%% (%d/%d live modules); "
                "ranking remains constrained to sys.modules."
                % (graph["catalog_coverage"] * 100.0, graph["catalog_matches"], graph["observed_modules"])
            )
            if self.catalog is not None and self.catalog.available:
                summary = self.catalog.summary()
                ref_source = "static-client-reference-catalog"
                ref_response = __import__("json").dumps(summary, ensure_ascii=True, sort_keys=True)
                self.store.add(evidence_id("lvl4_python_client", ref_source, ref_response),
                               "lvl4_python_client", ref_source, ref_response)
                self.log("FULL SCAN: static source catalog has %d modules; used for ranking only." % summary["module_count"])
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
                    "completed": False,
                }
            pending = list(state["pending"])
            inspected = set(state["inspected"])
            unavailable = set(state["unavailable"])
            result["modules_inspected"] = len(inspected)
            result["modules_unavailable"] = len(unavailable)
            max_passes = max(1, min(20, int(max_passes)))
            run_budget = min(MAX_MODULE_INSPECTIONS * max_passes, len(pending))
            result["modules_discovered"] = len(ordered)
            result["modules_scheduled"] = run_budget
            self.log(
                "FULL SCAN: %d loaded module names observed; %d pending; "
                "%d inspected in previous passes; autonomous budget %d (%d bounded passes)."
                % (inventory["total_count"], len(pending), len(inspected), run_budget, max_passes)
            )
            processed_this_run = 0
            # Qwen's planner is deliberately called once per FULL SCAN. Its first
            # choice seeds the pass; subsequent batches follow the already-ranked
            # deterministic queue, avoiding one expensive model round-trip per
            # eight REPL modules.
            planner_available = planner is not None

            while pending and processed_this_run < run_budget:
                candidates = pending[:min(MAX_MODULE_INSPECTIONS,
                                          run_budget - processed_this_run)]
                active_planner = planner if planner_available else None
                batch = choose_batch(active_planner, model, candidates, self.log, self.catalog)
                planner_available = False
                if not batch:
                    break
                source = build_batch_source(batch)
                batch_no = result["module_batches"] + 1
                if self.catalog is not None and self.catalog.available:
                    catalog_context = self.catalog.planner_context(batch)
                    context_source = "catalog-context:batch-%d" % batch_no
                    context_response = json.dumps(catalog_context, ensure_ascii=True, sort_keys=True)
                    self.store.add(evidence_id("lvl4_python_client", context_source, context_response),
                                   "lvl4_python_client", context_source, context_response)
                self.log(
                    "FULL SCAN: REPL batch %d (%d modules)"
                    % (batch_no, len(batch))
                )
                if self.diagnostics is not None:
                    with self.diagnostics.stage("module_batch", batch=batch_no,
                                                module_count=len(batch)):
                        response = self._execute(
                            "lvl4_python_client", source, "module batch %d" % batch_no
                        )
                else:
                    response = self._execute(
                        "lvl4_python_client", source, "module batch %d" % batch_no
                    )
                rows = parse_batch(response, batch)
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
                    else:
                        unavailable.add(row["module"])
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
                if state_path is not None:
                    save_state(state_path, state)
                else:
                    self._memory_checkpoint = state
                result["module_batches"] = batch_no
                result["modules_inspected"] = len(inspected)
                result["modules_unavailable"] = len(unavailable)
                self.log(
                    "FULL SCAN_PROGRESS run=%d/%d cumulative_inspected=%d pending=%d unavailable=%d batch=%d"
                    % (processed_this_run, run_budget, len(inspected), len(pending),
                       len(unavailable), batch_no)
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
            state["completed"] = not pending and not inventory["truncated"]
            if state_path is not None:
                save_state(state_path, state)
            else:
                self._memory_checkpoint = state
            result["elapsed_seconds"] = round(time.monotonic() - started, 1)
            if result["uninspected_modules"]:
                result["status"] = "bounded"
            elif result["errors"] or unavailable:
                result["status"] = "partial"
            else:
                result["status"] = "complete"

            self.log(
                "FULL SCAN %s: this_run=%d/%d; cumulative_inspected=%d; "
                "unavailable=%d; pending=%d; batches=%d; %.1f sec"
                % (
                    result["status"], processed_this_run, run_budget,
                    result["modules_inspected"], result["modules_unavailable"],
                    result["uninspected_modules"], result["module_batches"],
                    result["elapsed_seconds"],
                )
            )
            return result
        except Exception as exc:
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
