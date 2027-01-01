"""Sequential coordinator for the eight WoT research levels."""
import logging
import time

from .wotscaner_manager_tool import REPLTools
from .research_levels import LEVELS
from .local_static_scanner import LocalStaticScanner


class ScannerStateError(RuntimeError):
    pass


def _level4_module_record_is_runtime_module(module_data):
    """Reject sys.modules None-sentinels misreported as loaded modules."""
    if not isinstance(module_data, dict) or not module_data.get("import_ok"):
        return False
    if (module_data.get("was_loaded") and
            not module_data.get("file") and
            not module_data.get("path") and
            module_data.get("loader") in (None, "None", "NoneType")):
        return False
    return True


def _level5_resume_module_sets(saved_pages, eligible_modules=None):
    """Return completed and failed Level 5 pages for real Level 4 modules only."""
    completed = set()
    failed = set()
    eligible = (
        set(str(name) for name in eligible_modules)
        if eligible_modules is not None else None
    )
    if not isinstance(saved_pages, dict):
        return completed, failed
    for row in saved_pages.get("LateImportModuleNamespacePage", []):
        if not isinstance(row, dict):
            continue
        data = row.get("data") or {}
        if not isinstance(data, dict):
            continue
        module_name = data.get("module")
        if not module_name:
            continue
        module_name = str(module_name)
        if eligible is not None and module_name not in eligible:
            continue
        status = row.get("status")
        if (status == "inspected" and data.get("found") and
                data.get("next_offset") is None):
            completed.add(module_name)
        elif status == "failed" or not data.get("found"):
            failed.add(module_name)
    return completed, failed


class WoTScannerManager:
    """Own scan progression, validation, REPL serialization and result handoff."""

    def __init__(self, data_manager=None, repl_tools=None, logger=None,
                 event_callback=None, data_v2_manager=None, local_res_root=None):
        self.data = data_manager
        self.data_v2 = data_v2_manager
        self._active_scan_run_id = None
        self._active_scan_started_at = None
        self.repl = repl_tools or REPLTools()
        self.local_source = (
            LocalStaticScanner(local_res_root) if local_res_root else None
        )
        self._local_levels_scanned = set()
        self._local_member_names = set()
        self.logger = logger or logging.getLogger("wotapi.scanner")
        self.event_callback = event_callback
        self.level_index = 0
        self.level_states = dict((level, "LOCKED") for level in LEVELS)
        self.level_states[LEVELS[0]] = "READY"
        self.current_task = None
        self.last_error = None
        self.started_at = None
        self.completed_at = None
        self._restore_progress()

    def _restore_progress(self):
        """Restore only the contiguous, successfully completed level prefix."""
        if self.data is None and self.data_v2 is None:
            return
        try:
            saved = (
                self.data_v2.v2_read_progress()
                if self.data_v2 is not None else self.data.read_scan_state()
            )
        except Exception:
            self.logger.exception("Could not read persistent research status")
            return
        if not isinstance(saved, dict):
            return
        interrupted_id = saved.get("active_scan_run_id")
        interrupted_level = saved.get("active_scan_level")
        interrupted_started = saved.get("active_scan_started_at")
        if (self.data_v2 is not None and interrupted_id and
                interrupted_level in LEVELS and interrupted_started):
            try:
                self.data_v2.v2_finish_scan_run(
                    interrupted_id, interrupted_level, interrupted_started,
                    "interrupted", {"reason": "scanner_process_restarted"})
            except Exception:
                self.logger.exception("Could not close interrupted ScanRun")
            saved.pop("active_scan_run_id", None)
            saved.pop("active_scan_level", None)
            saved.pop("active_scan_started_at", None)
            try:
                self.data_v2.v2_write_progress(saved)
            except Exception:
                self.logger.exception("Could not clear interrupted run checkpoint")
        saved_levels = saved.get("levels", {})
        completed = 0
        restored = {}
        for index, level in enumerate(LEVELS):
            entry = saved_levels.get(level, {})
            state = entry.get("status") if isinstance(entry, dict) else None
            # Migration can only infer completion from existing records. That
            # is not proof that a multi-step scan finished successfully.
            # Keep the first legacy level (the executable baseline) for
            # compatibility, but never skip later levels solely on inferred
            # legacy completion markers.
            inferred_later_level = (
                index > 0 and isinstance(entry, dict) and
                entry.get("migration") == "inferred_from_existing_valid_records"
            )
            if state == "COMPLETE" and index == completed and not inferred_later_level:
                restored[level] = "COMPLETE"
                completed += 1
            else:
                restored[level] = "LOCKED"
        self.level_index = completed
        if completed < len(LEVELS):
            next_level = LEVELS[completed]
            entry = saved_levels.get(next_level, {})
            saved_status = entry.get("status") if isinstance(entry, dict) else None
            if saved_status == "ERROR":
                restored[next_level] = "ERROR"
                self.last_error = (
                    entry.get("last_error") or "Previous scan failed; retry this level.")
            elif saved_status in ("PARTIAL", "RUNNING"):
                restored[next_level] = "PARTIAL"
                self.last_error = (
                    "Previous scan was interrupted or incomplete; retry this level.")
            else:
                restored[next_level] = "READY"
        self.level_states = restored
        # Persist the conservative rollback so the same inferred completion
        # cannot advance the scanner again on the next application launch.
        if completed < len(LEVELS):
            active_entry = saved_levels.get(LEVELS[completed], {})
            if (isinstance(active_entry, dict) and
                    active_entry.get("migration") ==
                    "inferred_from_existing_valid_records" and
                    active_entry.get("status") == "COMPLETE"):
                self._persist_progress(LEVELS[completed], "READY")
        self.logger.info("Restored research progression: %d completed levels",
                         self.level_index)

    def _persist_progress(self, level=None, status=None, records=None, error=None):
        """Persist level state after each meaningful scanner transition."""
        if self.data is None and self.data_v2 is None:
            return
        try:
            if self.data_v2 is not None:
                saved = self.data_v2.v2_read_progress() or {
                    "schema_version": 1, "levels": {}}
            else:
                saved = self.data.read_scan_state() or {
                    "schema_version": 1, "levels": {}}
            entries = saved.setdefault("levels", {})
            for name in LEVELS:
                entries.setdefault(name, {
                    "status": "LOCKED", "records": 0,
                    "completed_at": None, "last_error": None})
            for name in LEVELS:
                entries[name]["status"] = self.level_states.get(name, "LOCKED")
            if level is not None:
                entry = entries[level]
                entry["status"] = status or self.level_states.get(level, "LOCKED")
                entry["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
                if records is not None:
                    # A resume pass can legitimately emit zero new records
                    # when all pages are already checkpointed. Keep the
                    # previously persisted level count in that case.
                    record_count = int(records)
                    if record_count > 0 or not entry.get("records"):
                        entry["records"] = record_count
                if status == "COMPLETE":
                    entry["completed_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
                    entry["last_error"] = None
                    # A real successful scan supersedes any legacy inference.
                    entry.pop("migration", None)
                elif error is not None:
                    entry["last_error"] = str(error)
            saved["schema_version"] = 1
            saved["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            saved["active_level"] = self.active_level()
            if self._active_scan_run_id:
                saved["active_scan_run_id"] = self._active_scan_run_id
                saved["active_scan_level"] = level
                saved["active_scan_started_at"] = self._active_scan_started_at
            else:
                saved.pop("active_scan_run_id", None)
                saved.pop("active_scan_level", None)
                saved.pop("active_scan_started_at", None)
            if self.data_v2 is not None:
                self.data_v2.v2_write_progress(saved)
            else:
                self.data.write_scan_state(saved)
        except Exception:
            self.logger.exception("Could not persist research progression")

    def _emit(self, event, **payload):
        message = {"component": "scanner", "event": event,
                   "time": time.time(), "payload": payload}
        if self.event_callback:
            try:
                self.event_callback(message)
            except Exception:
                self.logger.exception("Scanner event callback failed")
        return message

    def set_transport(self, transport):
        self.repl.attach(transport)
        self._emit("transport", connected=bool(
            transport and getattr(transport, "connected", False)))

    def active_level(self):
        if self.level_index >= len(LEVELS):
            return None
        return LEVELS[self.level_index]

    def status(self):
        return {
            "state": "BUSY" if self.current_task else
                     ("PARTIAL" if self.level_states.get(self.active_level()) == "PARTIAL"
                      else ("ERROR" if (
                          self.level_states.get(self.active_level()) == "ERROR"
                          or self.last_error) else "IDLE")),
            "active_level": self.active_level(),
            "level_index": self.level_index,
            "levels": dict(self.level_states),
            "task": self.current_task,
            "last_error": self.last_error,
            "repl": self.repl.health(),
        }

    def capture_loaded_modules(self):
        result = self.repl.run_probe(self.repl.loaded_modules_probe())
        if not result.get("ok"):
            raise ScannerStateError(result.get("error", "Module inventory failed"))
        return result.get("data", [])

    def import_one(self, module_name):
        result = self.repl.run_probe(
            self.repl.scan_module_probe(module_name, import_if_needed=True))
        if not result.get("ok"):
            raise ScannerStateError(result.get("error", "Module import probe failed"))
        return result.get("data")

    def scan_module_inventory(self, max_modules=None, import_unloaded=False,
                              max_imports=0, resume=False,
                              retry_failed_imports=False):
        """Study all loaded modules first, then import each unloaded candidate sequentially."""
        if self.current_task:
            raise ScannerStateError("Scanner is already executing a task")
        if max_modules is not None and int(max_modules) < 1:
            raise ValueError("max_modules must be positive")
        max_imports = int(max_imports or 0)
        if max_imports < 0:
            raise ValueError("max_imports cannot be negative")
        if import_unloaded and max_imports < 1:
            raise ValueError("Explicit imports require a positive max_imports batch limit")
        self.current_task = "module_inventory"
        self.last_error = None
        self.started_at = time.time()
        summary = {
            "level": LEVELS[3],
            "loaded_total": 0, "loaded_scanned": 0,
            "unloaded_total": 0, "unloaded_imported": 0,
            "unloaded_failed": 0, "dependency_loaded_scanned": 0,
            "failed_probes": 0, "persistence_errors": 0,
            "operation_counts": {}, "skipped": [], "packed_section": None,
            "complete": False,
            "timings": {"repl_seconds": 0.0, "persistence_seconds": 0.0,
                        "repl_calls": 0, "probe_seconds": {},
                        "persistence_calls": 0},
        }
        scanned = set()
        saved_module_failures = set()
        if resume and self.data_v2 is not None:
            try:
                saved_modules = self.data_v2.v2_read_resume_checkpoints(LEVELS[3])
                for saved_row in saved_modules.get("Module", []):
                    saved_data = saved_row.get("data") or {}
                    saved_name = saved_data.get("name")
                    if saved_name:
                        if saved_data.get("import_ok"):
                            scanned.add(str(saved_name))
                        else:
                            saved_error = str(saved_data.get("import_error") or "")
                            # Retry checkpoints written by the known probe-builder
                            # formatting bug fixed in v3.1; do not require a manual
                            # full retry of every previously failed module.
                            known_probe_builder_failure = (
                                "not enough arguments for format string" in saved_error)
                            if not retry_failed_imports and not known_probe_builder_failure:
                                scanned.add(str(saved_name))
                                saved_module_failures.add(str(saved_name))
            except Exception:
                self.logger.exception("Could not restore completed module checkpoints")
        summary["unloaded_failed"] += len(saved_module_failures)
        loaded_names = set()
        queue = []
        queued = set()
        completed = 0
        total = 0
        imported_count = 0
        owns_scan_run = (
            self.data_v2 is not None and self._active_scan_run_id is None
        )

        def run_probe_timed(label, probe_builder):
            probe_started = time.perf_counter()
            try:
                return self.repl.run_probe(probe_builder())
            finally:
                elapsed = time.perf_counter() - probe_started
                timings = summary["timings"]
                timings["repl_seconds"] += elapsed
                timings["repl_calls"] += 1
                timings["probe_seconds"][label] = (
                    timings["probe_seconds"].get(label, 0.0) + elapsed)

        def emit_progress(name, phase):
            self._emit("module_progress", module=name, phase=phase,
                       completed=completed, total=total,
                       percent=int((completed * 100.0) / max(1, total)))

        def scan_one(name, phase, import_if_needed):
            nonlocal completed, total
            if name in scanned:
                return None
            try:
                probe = run_probe_timed(
                    "loaded_module_probe" if phase == "loaded" else
                    ("dependency_module_probe" if phase == "dependency_loaded"
                     else "unloaded_module_probe"),
                    lambda: self.repl.scan_module_probe(name, import_if_needed))
                item = probe.get("data", {}) if probe.get("ok") else {
                    "name": name, "import_ok": False,
                    "import_error": probe.get("error", "Module probe failed"),
                    "traceback": probe.get("traceback")}
            except Exception as exc:
                item = {"name": name, "import_ok": False,
                        "import_error": repr(exc)}
            item["scan_phase"] = phase
            # Module details are persisted immediately; do not retain the
            # complete scan in the worker's memory.
            if self.data is not None or self.data_v2 is not None:
                try:
                    persist_started = time.perf_counter()
                    try:
                        self._persist_observation(
                            LEVELS[3], "Module", name, "scan_module_inventory",
                            item, status="inspected" if item.get("import_ok") else "failed")
                    finally:
                        summary["timings"]["persistence_seconds"] += (
                            time.perf_counter() - persist_started)
                        summary["timings"]["persistence_calls"] += 1
                    summary["persisted"] = summary.get("persisted", 0) + 1
                    summary["operation_counts"]["scan_module_inventory"] = (
                        summary["operation_counts"].get("scan_module_inventory", 0) + 1)
                except Exception:
                    self.logger.exception("Could not persist module scan: %s", name)
                    summary["persistence_errors"] = summary.get("persistence_errors", 0) + 1
            scanned.add(name)
            completed += 1
            if not item.get("import_ok") and phase != "unloaded":
                summary["failed_probes"] += 1
            if item.get("import_ok"):
                if phase == "loaded":
                    summary["loaded_scanned"] += 1
                elif phase == "unloaded":
                    summary["unloaded_imported"] += 1
                else:
                    summary["dependency_loaded_scanned"] += 1
            elif phase == "unloaded":
                summary["unloaded_failed"] += 1
            emit_progress(name, phase)
            for newly_loaded in item.get("newly_loaded_modules", []):
                if newly_loaded and newly_loaded not in scanned and newly_loaded not in queued:
                    queue.insert(0, (newly_loaded, "dependency_loaded", False))
                    queued.add(newly_loaded)
                    loaded_names.add(newly_loaded)
                    total += 1
            return item

        try:
            if owns_scan_run:
                run_info = self.data_v2.v2_start_scan_run(
                    LEVELS[3], {"operation": "module_inventory"})
                self._active_scan_run_id = run_info["scan_run_id"]
                self._active_scan_started_at = run_info["started_at"]
            inventory = run_probe_timed(
                "module_inventory_discovery", self.repl.module_inventory_probe)
            if not inventory.get("ok"):
                raise ScannerStateError(
                    "Module discovery failed: %s" % inventory.get("error"))
            data = inventory.get("data", {})
            summary["operation_counts"]["module_inventory_discovery"] = 1
            loaded = [item.get("name") for item in data.get("loaded", [])
                      if item.get("name")]
            loaded_names = set(loaded)
            candidates = data.get("candidates", [])
            candidate_names = []
            for candidate in candidates:
                name = candidate.get("name")
                if not name or name in candidate_names:
                    continue
                candidate_names.append(name)
                if not candidate.get("importable", True):
                    summary["skipped"].append({
                        "name": name,
                        "reason": "Native extension discovered through ResMgr; "
                                  "BigWorld resource importer does not load C extensions.",
                        "origins": candidate.get("origins", [])})
                    continue
                if name not in loaded_names and import_unloaded and name not in scanned:
                    queue.append((name, "unloaded", True))
                    queued.add(name)
            summary["loaded_total"] = len(loaded)
            summary["unloaded_total"] = len([
                name for name in candidate_names
                if name not in loaded_names
                and not any(x.get("name") == name for x in summary["skipped"])])
            total = sum(1 for name in loaded if name not in scanned) + len(queue)

            # Phase A: inspect every not-yet-inspected module already in sys.modules.
            for name in loaded:
                if name in scanned:
                    continue
                if max_modules is not None and completed >= int(max_modules):
                    break
                scan_one(name, "loaded", False)

            # Phase B: import and inspect one unloaded module at a time.
            # Modules loaded transitively by an import are inspected before the
            # next explicit import, and are never imported a second time.
            while (queue and
                   (max_modules is None or completed < int(max_modules)) and
                   (not import_unloaded or imported_count < max_imports)):
                name, phase, import_flag = queue.pop(0)
                queued.discard(name)
                if name in scanned:
                    continue
                if name in loaded_names and import_flag:
                    phase = "dependency_loaded"
                    import_flag = False
                item = scan_one(name, phase, import_flag)
                if phase == "unloaded" and import_flag:
                    imported_count += 1
                if item is not None and phase == "unloaded" and item.get("import_ok"):
                    # Re-enumerate the imported package's own __path__ using
                    # both pkgutil and the BigWorld resource filesystem.
                    if item.get("path"):
                        try:
                            package_result = run_probe_timed(
                                "imported_package_probe",
                                lambda: self.repl.package_probe(name))
                            if package_result.get("ok"):
                                for child in package_result.get("data", {}).get("children", []):
                                    child_name = name + "." + child.get("name", "")
                                    if (child_name and child_name not in scanned
                                            and child_name not in queued):
                                        queue.append((child_name, "unloaded", True))
                                        queued.add(child_name)
                                        total += 1
                        except Exception:
                            self.logger.exception(
                                "Could not enumerate imported package: %s", name)

            packed = run_probe_timed(
                "packed_section_discovery",
                self.repl.packed_section_discovery_probe)
            summary["packed_section"] = packed.get("data") if packed.get("ok") else {
                "error": packed.get("error")}
            if not packed.get("ok"):
                if self.data is not None or self.data_v2 is not None:
                    self._persist_observation(
                        LEVELS[3], "PackedSectionDiscovery",
                        "packed-section-discovery", "packed_section_discovery",
                        {"error": packed.get("error"),
                         "traceback": packed.get("traceback")},
                        status="failed")
                summary["failed_probes"] += 1
            summary["resource_discovery"] = data.get("resource_discovery", {})
            summary["processed"] = completed
            summary["imports_attempted"] = imported_count
            summary["imports_pending"] = (
                summary["unloaded_total"] if not import_unloaded else len(queue))
            # total already includes the pending import queue; do not
            # count that queue twice in the Continue/progress estimate.
            summary["remaining"] = max(0, total - completed)
            summary["inventory_complete"] = (
                completed >= total and (not import_unloaded or not queue))
            summary["complete"] = (
                not summary["failed_probes"] and
                not summary["persistence_errors"] and
                summary["inventory_complete"])
            self._emit("module_inventory_complete", **{
                key: value for key, value in summary.items()
                if key not in ("modules", "packed_section", "skipped")})
            if owns_scan_run:
                self._finish_v2_scan_run(
                    "completed" if summary["complete"] else "partial",
                    summary)
            return summary
        except Exception as exc:
            self.last_error = repr(exc)
            if self.data is not None or self.data_v2 is not None:
                try:
                    self._persist_observation(
                        LEVELS[3], "FailedProbe", "module-inventory",
                        "module_inventory",
                        {"error": repr(exc)}, status="failed")
                    summary["failed_probes"] += 1
                except Exception:
                    summary["persistence_errors"] += 1
                    self.logger.exception(
                        "Could not persist failed module inventory evidence")
            if owns_scan_run:
                self._finish_v2_scan_run(
                    "partial" if summary["failed_probes"] else "failed",
                    summary, repr(exc))
            self.logger.exception("Module inventory failed")
            self._emit("error", operation="module_inventory", error=repr(exc))
            raise
        finally:
            self.current_task = None
            self.completed_at = time.time()

    def discover_packed_sections(self):
        result = self.repl.run_probe(self.repl.packed_section_discovery_probe())
        if not result.get("ok"):
            raise ScannerStateError(result.get("error", "PackedSection discovery failed"))
        return result.get("data")

    def inspect_packed_section(self, resource_path, max_items=1000,
                               max_depth=5, include_binary=False):
        result = self.repl.run_probe(
            self.repl.packed_section_probe(resource_path, max_items,
                                           max_depth, include_binary))
        if not result.get("ok"):
            raise ScannerStateError(result.get("error", "PackedSection inspection failed"))
        return result.get("data")

    def baseline_inventory(self):
        self._emit("progress", phase="baseline", percent=0)
        results = self.repl.execute_sequence(self.repl.inventory_sequence())
        failed = [item for item in results
                  if not item["result"].get("ok", False)]
        if failed:
            raise ScannerStateError("Baseline inventory failed: %s" %
                                    failed[0]["operation"])
        self._emit("progress", phase="baseline", percent=100)
        return results

    def run_probe(self, source, operation="custom"):
        if self.current_task:
            raise ScannerStateError("Scanner is already executing a task")
        self.current_task = operation
        self.last_error = None
        self.started_at = time.time()
        self._emit("started", operation=operation)
        try:
            result = self.repl.run_probe(source)
            if not result.get("ok"):
                raise ScannerStateError(result.get("error", "Probe failed"))
            self._emit("completed", operation=operation)
            return result
        except Exception as exc:
            self.last_error = repr(exc)
            self.logger.exception("Scanner operation failed: %s", operation)
            self._emit("error", operation=operation, error=repr(exc))
            raise
        finally:
            self.current_task = None
            self.completed_at = time.time()

    def _persist_observation(self, level, record_type, qualified_name,
                             operation, data, status="inspected", source=None):
        if self.data is None and self.data_v2 is None:
            raise ScannerStateError("WOTDATA manager is not attached")
        if not isinstance(data, dict):
            data = {"items": data}
        if self.data_v2 is not None:
            # The v2 data-manager process is the only writer. Legacy WOTDATA is
            # intentionally not modified during the migration period.
            scan_run_id = self._active_scan_run_id
            if source and source.get("kind") == "local_static":
                scan_run_id = None
            return self.data_v2.v2_store_observation(
                level, record_type, qualified_name, operation, data, status,
                scan_run_id, source)
        if self.data is not None:
            record = self.data.build_scan_record(
                record_type, qualified_name, level,
                source=source or {"kind": "live_repl", "runtime": "WoT Python 2.7",
                                  "operation": operation},
                data=data, status=status)
            return self.data.upsert_record(level, record)
        raise ScannerStateError("No WOTDATA writer is attached")

    def _scan_local_source(self, level, summary, force_full=False):
        """Collect prepared local res/ evidence into the same WOTDATA run."""
        result = {"available": False, "observations": 0, "errors": 0}
        if self.local_source is None or not self.local_source.available():
            result["reason"] = "project res/ source is unavailable"
            return result
        result["available"] = True
        changed_paths = None
        removed_paths = []
        try:
            # Refresh path/stat inventory on every request so changes made while the GUI is open are visible.
            fingerprint = self.local_source.inventory_fingerprint(force=True)
            saved_progress = (
                self.data_v2.v2_read_progress()
                if self.data_v2 is not None else None
            ) or {}
            local_state = saved_progress.get("local_source", {})
            level_state = local_state.get("levels", {}).get(level, {})
            previous_files = level_state.get("files", {})
            current_files = fingerprint.get("files", {})
            changed_paths = sorted(
                path for path, metadata in current_files.items()
                if previous_files.get(path) != metadata
            )
            removed_paths = sorted(set(previous_files) - set(current_files))
            if (not force_full and not changed_paths and not removed_paths
                    and level_state.get("algorithm") == fingerprint.get("algorithm")):
                result["skipped"] = "unchanged persistent local res/ inventory"
                result["fingerprint"] = fingerprint["digest"]
                result["file_count"] = fingerprint["file_count"]
                result["changed_files"] = 0
                result["removed_files"] = 0
                self._local_levels_scanned.add(level)
                self._emit(
                    "scan_progress", level=level, percent=8,
                    message="Local res/ unchanged; reused persistent scan checkpoint")
                return result
            if force_full:
                changed_paths = None
            result["changed_files"] = (
                fingerprint["file_count"] if changed_paths is None
                else len(changed_paths))
            result["removed_files"] = len(removed_paths)
        except Exception as exc:
            self.logger.exception("Could not check persistent local source checkpoint")
            result["checkpoint_warning"] = repr(exc)
            fingerprint = None
        self._emit("scan_progress", level=level, percent=3,
                   message="Scanning prepared local res/ source")
        try:
            for item in self.local_source.scan_level(level, changed_paths=changed_paths):
                if item.get("record_type") == "ClassMember":
                    self._local_member_names.add(item.get("qualified_name"))
                try:
                    source = {
                        "kind": "local_static",
                        "path": item.get("source_path") or ".",
                        "root": str(self.local_source.root),
                    }
                    self._persist_observation(
                        level, item["record_type"], item["qualified_name"],
                        item["operation"], item.get("data") or {},
                        status=item.get("status", "discovered"), source=source)
                    result["observations"] += 1
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append(item["operation"])
                except Exception:
                    result["errors"] += 1
                    summary["persistence_errors"] += 1
                    self.logger.exception(
                        "Could not persist local evidence for %s",
                        item.get("qualified_name", "<unknown>"))
                if result["observations"] and result["observations"] % 100 == 0:
                    self._emit(
                        "scan_progress", level=level,
                        percent=min(8, 3 + result["observations"] // 1000),
                        message="Local evidence: %d records" % result["observations"])
            if ((removed_paths or (changed_paths and not force_full))
                    and result["errors"] == 0):
                changed_preview = changed_paths or []
                self._persist_observation(
                    level, "LocalResourceChangeSet", "local-res-change-set",
                    "local_resource_changes",
                    {"changed_count": len(changed_preview),
                     "changed_paths": changed_preview[:2000],
                     "changed_paths_truncated": len(changed_preview) > 2000,
                     "removed_paths": removed_paths[:2000],
                     "removed_paths_truncated": len(removed_paths) > 2000,
                     "full_rescan": bool(force_full)},
                    status="inspected",
                    source={"kind": "local_static", "root": str(self.local_source.root)})
                result["observations"] += 1
                summary["observations"] += 1
                summary["records"] += 1
            if result["errors"] == 0 and fingerprint is not None and self.data_v2 is not None:
                latest_progress = self.data_v2.v2_read_progress() or {
                    "schema_version": 1, "levels": {}}
                local_state = latest_progress.setdefault("local_source", {})
                local_levels = local_state.setdefault("levels", {})
                local_levels[level] = {
                    "fingerprint": fingerprint["digest"],
                    "algorithm": fingerprint["algorithm"],
                    "file_count": fingerprint["file_count"],
                    "directory_count": fingerprint["directory_count"],
                    "files": fingerprint.get("files", {}),
                    "observations": result["observations"],
                    "changed_files": result.get("changed_files", 0),
                    "removed_files": result.get("removed_files", 0),
                    "completed_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                }
                self.data_v2.v2_write_progress(latest_progress)
                result["fingerprint"] = fingerprint["digest"]
                result["file_count"] = fingerprint["file_count"]
            if result["errors"] == 0:
                self._local_levels_scanned.add(level)
        except Exception as exc:
            result["error"] = repr(exc)
            result["errors"] += 1
            summary["failed_probes"] += 1
            try:
                self._persist_observation(
                    level, "LocalSourceFailure", "local-res:" + level,
                    "local_static_scan", {"error": repr(exc)},
                    status="failed",
                    source={"kind": "local_static", "path": "."})
                summary["observations"] += 1
                summary["records"] += 1
            except Exception:
                summary["persistence_errors"] += 1
                self.logger.exception("Could not persist local source failure")
            self.logger.exception("Local source scan failed for %s", level)
        return result

    def _finish_v2_scan_run(self, status, summary, error=None):
        """Append a terminal ScanRun event; never mask the scan result."""
        if self.data_v2 is None or not self._active_scan_run_id:
            return
        finished = False
        try:
            self.data_v2.v2_finish_scan_run(
                self._active_scan_run_id, summary["level"],
                self._active_scan_started_at, status,
                {
                    "observations": summary.get("observations", 0),
                    "records": summary.get("records", 0),
                    "failed_probes": summary.get("failed_probes", 0),
                    "persistence_errors": summary.get("persistence_errors", 0),
                    "operations": summary.get("operation_counts", {}),
                    # Level 4 timing data is nested under module_summary when
                    # scan_level owns the ScanRun lifecycle.
                    "timings": summary.get("timings") or
                               (summary.get("module_summary") or {}).get("timings"),
                },
                error,
            )
            finished = True
        except Exception:
            self.logger.exception("Could not persist terminal ScanRun event")
        if finished:
            self._active_scan_run_id = None
            self._active_scan_started_at = None
            # Clear the pointer only after the terminal event is durable.
            self._persist_progress(
                summary["level"], self.level_states.get(summary["level"]),
                records=summary.get("records"),
                error=error)

    def scan_level(self, level, options=None):
        """Run one bounded, passive level plan and persist each observation."""
        active_level = self.active_level()
        refreshing_completed = (
            level in LEVELS and self.level_states.get(level) == "COMPLETE"
            and LEVELS.index(level) < self.level_index
        )
        if level != active_level and not refreshing_completed:
            raise ScannerStateError(
                "Research must proceed in order; expected %s, got %s" %
                (active_level, level))
        if self.current_task:
            raise ScannerStateError("Scanner is already busy")
        if not self.repl.health().get("connected"):
            raise ScannerStateError("REPL transport is not connected")

        options = options or {}
        self.current_task = {"level": level}
        self.level_states[level] = "RUNNING"
        self._persist_progress(level, "RUNNING")
        self.last_error = None
        self.started_at = time.time()
        self._emit("scan_progress", level=level, percent=0,
                   message="Preparing passive research")
        summary = {"level": level, "observations": 0, "records": 0,
                   "failed_probes": 0, "persistence_errors": 0,
                   "operations": [], "complete": False}

        def save_result(operation, record_type, name, result,
                        status_override=None):
            ok = bool(result.get("ok"))
            data = result.get("data")
            if not isinstance(data, dict):
                data = {"items": data}
            if not ok:
                data = {
                    "error": result.get("error", "unknown probe error"),
                    "traceback": result.get("traceback"),
                    "result": data,
                }
            status = status_override or ("inspected" if ok else "failed")
            self._persist_observation(
                level, record_type, name, operation, data, status=status)
            summary["observations"] += 1
            summary["records"] += 1
            if not ok:
                summary["failed_probes"] += 1
            summary["operations"].append(operation)

        def run_probe(operation, record_type, name, source, percent,
                      status_override=None):
            # REPLTools probe builders are not fully uniform: most return
            # generated Python source, while capabilities_probe() already
            # executes and returns a decoded result dictionary.
            if isinstance(source, dict):
                result = source
            else:
                result = self.repl.run_probe(source)
            if not isinstance(result, dict):
                raise ScannerStateError(
                    "%s returned an invalid probe result: %s" %
                    (operation, type(result).__name__))
            save_result(operation, record_type, name, result,
                        status_override=status_override(result)
                        if callable(status_override) else status_override)
            self._emit("scan_progress", level=level, percent=percent,
                       message=operation)
            return result

        try:
            if self.data_v2 is not None:
                run_info = self.data_v2.v2_start_scan_run(
                    level, {"options": options, "sources": ["local_static", "live_repl"]})
                self._active_scan_run_id = run_info["scan_run_id"]
                self._active_scan_started_at = run_info["started_at"]
                self._persist_progress(level, "RUNNING")

            summary["local_source"] = self._scan_local_source(level, summary, force_full=bool(options.get("force_full", False)))

            if level == LEVELS[0]:
                plan = (
                    ("capabilities", "RuntimeCapabilities", "runtime",
                     self.repl.capabilities_probe(), 12),
                    ("sys_path", "ImportArchitecture", "sys.path",
                     self.repl.sys_path_probe(), 24),
                    ("runtime_health", "RuntimeHealth", "runtime-health",
                     self.repl.runtime_health_probe(), 52),
                    ("engine_api", "EngineAPI", "BigWorld",
                     self.repl.engine_api_probe(), 66),
                    ("resource_api", "ResourceAPI", "ResMgr",
                     self.repl.resource_api_probe(), 80),
                )
                for operation, record_type, name, source, percent in plan:
                    run_probe(operation, record_type, name, source, percent)

                # Inspect every loaded module in deterministic bounded pages.
                offset = 0
                page_index = 0
                while True:
                    page = self.repl.run_probe(
                        self.repl.engine_registry_probe(
                            max_modules=25, offset=offset))
                    if not page.get("ok"):
                        raise ScannerStateError("engine_registries page failed: %s" %
                                                page.get("error", "unknown error"))
                    data = page.get("data") or {}
                    data["page_index"] = page_index
                    self._persist_observation(
                        level, "EngineRegistryPage",
                        "engine-registries-page-%04d" % page_index,
                        "engine_registries", data)
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append("engine_registries")
                    next_offset = data.get("next_offset")
                    if next_offset is None:
                        break
                    if int(next_offset) <= offset:
                        raise ScannerStateError("engine_registries pagination did not advance")
                    offset = int(next_offset)
                    page_index += 1
                self._emit("scan_progress", level=level, percent=94,
                           message="engine_registries complete")

                # Inventory every already-loaded module without importing it.
                offset = 0
                page_index = 0
                while True:
                    page = self.repl.run_probe(
                        self.repl.loaded_module_page_probe(offset, 300))
                    if not page.get("ok"):
                        raise ScannerStateError("loaded_modules page failed: %s" %
                                                page.get("error", "unknown error"))
                    data = page.get("data") or {}
                    data["page_index"] = page_index
                    self._persist_observation(
                        level, "LoadedModulePage",
                        "loaded-modules-page-%04d" % page_index,
                        "loaded_modules", data)
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append("loaded_modules")
                    next_offset = data.get("next_offset")
                    if next_offset is None:
                        break
                    if int(next_offset) <= offset:
                        raise ScannerStateError("loaded_modules pagination did not advance")
                    offset = int(next_offset)
                    page_index += 1

                # Persist all importer-cache entries in small REPL pages.
                offset = 0
                page_index = 0
                while True:
                    page = self.repl.run_probe(
                        self.repl.import_system_probe(max_cache=400, offset=offset))
                    if not page.get("ok"):
                        raise ScannerStateError("import_system page failed: %s" %
                                                page.get("error", "unknown error"))
                    data = page.get("data") or {}
                    data["page_index"] = page_index
                    self._persist_observation(
                        level, "ImportSystemPage",
                        "import-system-page-%04d" % page_index,
                        "import_system", data)
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append("import_system")
                    next_offset = data.get("cache_next_offset")
                    if next_offset is None:
                        break
                    if int(next_offset) <= offset:
                        raise ScannerStateError("import_system pagination did not advance")
                    offset = int(next_offset)
                    page_index += 1
                self._emit("scan_progress", level=level, percent=82,
                           message="import_system complete")

                # Page through core native namespaces, including nested ResMgr.DataSection.
                namespace_targets = (
                    "BigWorld", "ResMgr", "ResMgr.DataSection",
                    "Math", "Keys", "GUI", "AvatarInputHandler")
                for target_index, target_name in enumerate(namespace_targets):
                    offset = 0
                    page_index = 0
                    while True:
                        page = self.repl.run_probe(
                            self.repl.namespace_page_probe(target_name, offset, 200))
                        if not page.get("ok"):
                            raise ScannerStateError(
                                "namespace page failed for %s: %s" %
                                (target_name, page.get("error", "unknown error")))
                        data = page.get("data") or {}
                        if not data.get("found"):
                            self._persist_observation(
                                level, "NamespaceUnavailable", target_name,
                                "namespace_page", data, status="unavailable")
                            summary["observations"] += 1
                            summary["records"] += 1
                            summary["operations"].append("namespace_page")
                            break
                        data["page_index"] = page_index
                        self._persist_observation(
                            level, "NamespacePage",
                            "%s-page-%04d" % (target_name.replace(".", "-"), page_index),
                            "namespace_page", data)
                        summary["observations"] += 1
                        summary["records"] += 1
                        summary["operations"].append("namespace_page")
                        next_offset = data.get("next_offset")
                        if next_offset is None:
                            break
                        if int(next_offset) <= offset:
                            raise ScannerStateError(
                                "namespace pagination did not advance: %s" % target_name)
                        offset = int(next_offset)
                        page_index += 1
                self._emit("scan_progress", level=level, percent=90,
                           message="core namespaces complete")

            elif level == LEVELS[1]:
                # Reference candidates are recorded without importing them.
                candidate_result = self.repl.run_probe(
                    self.repl.native_interface_candidates_probe())
                if not candidate_result.get("ok"):
                    raise ScannerStateError(
                        "native interface candidate probe failed: %s" %
                        candidate_result.get("error", "unknown error"))
                self._persist_observation(
                    level, "NativeInterfaceCandidates", "native-interface-reference",
                    "native_interface_candidates", candidate_result.get("data") or {})
                summary["observations"] += 1
                summary["records"] += 1
                summary["operations"].append("native_interface_candidates")

                # Discover component and runtime-link surfaces across every loaded
                # module. Each REPL call handles a small module page; no imports.
                loaded_names = []
                if self.data_v2 is not None:
                    # Reuse the authoritative Level 1 runtime inventory.
                    # This avoids enumerating sys.modules a second time and
                    # guarantees Level 2 starts from the exact same snapshot.
                    saved_inventory = self.data_v2.v2_read_resume_checkpoints(
                        LEVELS[0])
                    saved_pages = saved_inventory.get("LoadedModulePage", [])
                    seen_module_names = set()
                    for saved_page in sorted(
                            saved_pages,
                            key=lambda row: int(
                                (row.get("data") or {}).get("page_index", 0))):
                        for module_row in (saved_page.get("data") or {}).get(
                                "items", []):
                            module_name = (
                                module_row.get("name")
                                if isinstance(module_row, dict)
                                else module_row)
                            if module_name and module_name not in seen_module_names:
                                seen_module_names.add(module_name)
                                loaded_names.append(str(module_name))
                if not loaded_names:
                    # Legacy databases or incomplete Level 1 inventories keep
                    # the original passive live-REPL fallback.
                    loaded_names_result = self.repl.run_probe(
                        self.repl.loaded_module_names_probe())
                    if not loaded_names_result.get("ok"):
                        raise ScannerStateError(
                            "loaded module snapshot failed: %s" %
                            loaded_names_result.get("error", "unknown error"))
                    loaded_names = loaded_names_result.get("data") or []
                self._emit(
                    "scan_progress", level=level, percent=8,
                    message="Using %d loaded modules from Level 1" %
                            len(loaded_names))
                seen_classes = set()
                seen_globals = set()
                completed_class_targets = set()
                completed_global_targets = set()
                class_resume_offsets = {}
                global_resume_offsets = {}
                module_resume_offset = 0
                module_resume_page_index = 0
                module_scan_complete = False
                if options.get("resume") and (
                        self.data_v2 is not None or self.data is not None):
                    try:
                        if self.data_v2 is not None:
                            saved_checkpoints = (
                                self.data_v2.v2_read_resume_checkpoints(level))
                            saved_class_pages = saved_checkpoints.get(
                                "ClassMemberPage", [])
                        else:
                            saved_class_pages = self.data.read_page_by_type(
                                level, "ClassMemberPage", 0, 100000)
                        for saved_page in saved_class_pages:
                            saved_data = saved_page.get("data") or {}
                            saved_target = saved_data.get("target")
                            if not saved_target:
                                saved_name = saved_page.get("qualified_name", "")
                                marker = "-members-"
                                if marker in saved_name:
                                    saved_target = saved_name.rsplit(
                                        marker, 1)[0].replace("-", ".")
                            if saved_target:
                                saved_next = saved_data.get("next_offset")
                                if saved_next is None:
                                    completed_class_targets.add(saved_target)
                                else:
                                    class_resume_offsets[saved_target] = max(
                                        class_resume_offsets.get(saved_target, 0),
                                        int(saved_next))
                        saved_global_pages = (
                            saved_checkpoints.get("GlobalContainerPage", [])
                            if self.data_v2 is not None else
                            self.data.read_page_by_type(
                                level, "GlobalContainerPage", 0, 100000))
                        for saved_page in saved_global_pages:
                            saved_data = saved_page.get("data") or {}
                            saved_target = (saved_data.get("module"),
                                            saved_data.get("name"))
                            if saved_target[0] and saved_target[1]:
                                saved_next = saved_data.get("next_offset")
                                if saved_next is None:
                                    completed_global_targets.add(saved_target)
                                else:
                                    global_resume_offsets[saved_target] = max(
                                        global_resume_offsets.get(saved_target, 0),
                                        int(saved_next))
                        saved_inventory_pages = (
                            saved_checkpoints.get("RuntimeComponentInventory", [])
                            if self.data_v2 is not None else
                            self.data.read_page_by_type(
                                level, "RuntimeComponentInventory", 0, 100000))
                        for saved_page in saved_inventory_pages:
                            saved_data = saved_page.get("data") or {}
                            if not saved_data.get("expansion_complete"):
                                continue
                            saved_next = saved_data.get("next_offset")
                            if saved_next is None:
                                module_scan_complete = True
                            else:
                                module_resume_offset = max(
                                    module_resume_offset, int(saved_next))
                                module_resume_page_index = max(
                                    module_resume_page_index,
                                    int(saved_data.get("page_index", 0)) + 1)
                    except Exception:
                        self.logger.exception(
                            "Could not load completed lvl2 page checkpoints")
                # One combined pass avoids scanning every loaded module twice.
                operation = "wot_combined_inventory"
                record_type = "RuntimeComponentInventory"
                probe_builder = self.repl.wot_combined_page_probe
                label = "component-runtime"
                progress_base = 10
                offset = module_resume_offset
                page_index = module_resume_page_index
                total_modules = None
                expanded_pages = 0
                while not module_scan_complete:
                    page = self.repl.run_probe(probe_builder(loaded_names, offset, 20))
                    if not page.get("ok"):
                        raise ScannerStateError(
                            "%s page failed at offset %d: %s" %
                            (operation, offset, page.get("error", "unknown error")))
                    data = page.get("data") or {}
                    data["page_index"] = page_index
                    total_modules = data.get("total_modules", total_modules)
                    self._persist_observation(
                        level, record_type,
                        "%s-page-%05d" % (label, page_index),
                        operation, data)
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append(operation)

                    # Expand classes and containers in small sequential REPL batches.
                    deep_targets = []
                    for module_row in data.get("modules", []):
                        module_name = module_row.get("module")
                        for global_row in module_row.get("globals", []):
                            global_name = global_row.get("name")
                            if (not module_name or not global_name or
                                    not global_row.get("container_type") or
                                    global_row.get("item_count", 0) <= 0):
                                continue
                            global_target = (str(module_name), str(global_name))
                            if global_target in seen_globals:
                                continue
                            seen_globals.add(global_target)
                            if global_target in completed_global_targets:
                                continue
                            deep_targets.append({
                                "kind": "global", "module": global_target[0],
                                "name": global_target[1],
                                "target": global_target[0] + "." + global_target[1],
                                "offset": global_resume_offsets.get(global_target, 0),
                                "page_index": int(global_resume_offsets.get(
                                    global_target, 0) / 200)})
                        for class_row in module_row.get("classes", []):
                            class_name = class_row.get("name")
                            if not module_name or not class_name:
                                continue
                            class_target = str(module_name) + "." + str(class_name)
                            if class_target in seen_classes:
                                continue
                            seen_classes.add(class_target)
                            if class_target in completed_class_targets:
                                continue
                            class_offset = class_resume_offsets.get(class_target, 0)
                            deep_targets.append({
                                "kind": "class", "module": str(module_name),
                                "name": str(class_name), "target": class_target,
                                "offset": class_offset,
                                "page_index": int(class_offset / 200)})

                    # Adapt the number of passive targets per REPL round-trip.
                    # Keep the ceiling conservative for the 32-bit WoT Python 2.7 process.
                    batch_size = 2
                    batch_min = 1
                    batch_max = 4
                    while deep_targets:
                        batch = deep_targets[:batch_size]
                        del deep_targets[:batch_size]
                        batch_result = self.repl.run_probe(
                            self.repl.deep_targets_page_probe(
                                batch, 200, max_targets=batch_size))
                        if not batch_result.get("ok"):
                            raise ScannerStateError(
                                "deep target batch failed: %s" %
                                batch_result.get("error", "unknown error"))
                        metrics = batch_result.get("_repl_metrics", {})
                        duration = float(metrics.get("duration_seconds", 0.0) or 0.0)
                        response_chars = int(metrics.get("response_chars", 0) or 0)
                        previous_batch_size = batch_size
                        if duration >= 8.0 or response_chars >= 512000:
                            batch_size = max(batch_min, batch_size - 1)
                        elif duration > 0.0 and duration <= 2.5 and response_chars <= 96000:
                            batch_size = min(batch_max, batch_size + 1)
                        if batch_size != previous_batch_size:
                            self._emit(
                                "scan_progress", level=level,
                                percent=min(98, progress_base + int(
                                    35.0 * min(1.0, float(offset + 20) /
                                               max(1, len(loaded_names))))),
                                message="Adaptive REPL batch size: %d -> %d "
                                        "(%.2fs, %d chars)" %
                                        (previous_batch_size, batch_size,
                                         duration, response_chars))
                        batch_data = batch_result.get("data") or {}
                        for target_result in batch_data.get("results", []):
                            target_kind = target_result.get("kind")
                            target_name = target_result.get("target") or (
                                str(target_result.get("module")) + "." +
                                str(target_result.get("name")))
                            target_offset = int(target_result.get("offset", 0))
                            target_next = target_result.get("next_offset")
                            target_page_index = int(target_offset / 200)
                            if target_kind == "class":
                                if not target_result.get("found"):
                                    self._persist_observation(
                                        level, "ClassUnavailable", target_name,
                                        "class_member_page", target_result,
                                        status="unavailable")
                                else:
                                    self._persist_observation(
                                        level, "ClassMemberPage",
                                        "%s-members-%04d" %
                                        (target_name.replace(".", "-"),
                                         target_page_index),
                                        "class_member_page", target_result)
                                    if target_next is None:
                                        completed_class_targets.add(target_name)
                                    else:
                                        class_resume_offsets[target_name] = int(
                                            target_next)
                                        deep_targets.append({
                                            "kind": "class",
                                            "module": target_result.get("module"),
                                            "name": target_result.get("name"),
                                            "target": target_name,
                                            "offset": int(target_next)})
                            elif target_kind == "global":
                                global_target = (target_result.get("module"),
                                                 target_result.get("name"))
                                self._persist_observation(
                                    level, "GlobalContainerPage",
                                    "%s-%s-items-%04d" %
                                    (str(global_target[0]).replace(".", "-"),
                                     global_target[1], target_page_index),
                                    "global_container_page", target_result)
                                if target_next is None:
                                    completed_global_targets.add(global_target)
                                else:
                                    global_resume_offsets[global_target] = int(
                                        target_next)
                                    deep_targets.append({
                                        "kind": "global",
                                        "module": global_target[0],
                                        "name": global_target[1],
                                        "target": target_name,
                                        "offset": int(target_next)})
                            summary["observations"] += 1
                            summary["records"] += 1
                            summary["operations"].append(
                                "class_member_page" if target_kind == "class"
                                else "global_container_page")
                            expanded_pages += 1
                        if expanded_pages and expanded_pages % 10 == 0:
                            progress = progress_base + int(
                                35.0 * min(1.0, float(offset + 20) /
                                           max(1, len(loaded_names))))
                            self._emit(
                                "scan_progress", level=level,
                                percent=min(98, progress),
                                message="%s: expanded %d class/container pages" %
                                (operation, expanded_pages))

                    # Mark the module page resumable only after every discovered
                    # class and container on that page has been expanded.
                    data["expansion_complete"] = True
                    self._persist_observation(
                        level, record_type,
                        "%s-page-%05d" % (label, page_index),
                        operation, data)

                    next_offset = data.get("next_offset")
                    if next_offset is None:
                        break
                    if int(next_offset) <= offset:
                        raise ScannerStateError(
                            "%s pagination did not advance at offset %d" %
                            (operation, offset))
                    offset = int(next_offset)
                    page_index += 1
                    if page_index % 10 == 0:
                        self._emit(
                            "scan_progress", level=level,
                            percent=min(98, progress_base + page_index),
                            message="%s: %d/%s loaded modules" %
                            (operation, offset, total_modules))

            elif level == LEVELS[2]:
                # Runtime package discovery is an explicit REPL phase. Keep it
                # separate from local AST inventory so a local-only run cannot
                # silently satisfy this level.
                loaded_result = self.repl.run_probe(
                    self.repl.loaded_modules_probe())
                if not loaded_result.get("ok"):
                    raise ScannerStateError(
                        "REPL loaded-package inventory failed: %s" %
                        loaded_result.get("error", "unknown error"))
                loaded_rows = loaded_result.get("data") or []
                loaded_packages = {}
                for item in loaded_rows:
                    if not isinstance(item, dict) or item.get("path") is None:
                        continue
                    name = item.get("name")
                    if name:
                        loaded_packages[str(name)] = item

                self._persist_observation(
                    level, "PackageRuntimeInventory", "repl-loaded-packages",
                    "repl_package_inventory", {
                        "source": "live_repl",
                        "loaded_module_count": len(loaded_rows),
                        "loaded_package_count": len(loaded_packages),
                        "packages": [{
                            "name": name,
                            "file": row.get("file"),
                            "package": row.get("package"),
                            "path": row.get("path"),
                        } for name, row in sorted(loaded_packages.items())],
                    },
                    source={"kind": "live_repl", "runtime": "WoT Python 2.7"})
                summary["observations"] += 1
                summary["records"] += 1
                summary["operations"].append("repl_package_inventory")

                total = len(loaded_packages)
                for index, (name, item) in enumerate(sorted(loaded_packages.items())):
                    result = self.repl.run_probe(self.repl.package_probe(name))
                    if not result.get("ok"):
                        package_data = {
                            "name": name, "module_file": item.get("file"),
                            "loaded": True, "is_package": True,
                            "error": result.get("error"),
                            "traceback": result.get("traceback"),
                        }
                        self._persist_observation(
                            level, "PackageRuntime", name, "repl_package_probe",
                            package_data, status="failed",
                            source={"kind": "live_repl", "runtime": "WoT Python 2.7"})
                        summary["failed_probes"] += 1
                    else:
                        package_data = result.get("data") or {}
                        package_data.update({
                            "module_file": item.get("file"),
                            "loaded": True, "is_package": True,
                            "runtime_confirmed": True,
                        })
                        self._persist_observation(
                            level, "PackageRuntime", name, "repl_package_probe",
                            package_data,
                            source={"kind": "live_repl", "runtime": "WoT Python 2.7"})
                    summary["operations"].append("repl_package_probe")
                    summary["observations"] += 1
                    summary["records"] += 1
                    percent = 10 + int((80.0 * (index + 1)) / max(1, total))
                    self._emit("scan_progress", level=level, percent=percent,
                               message="REPL package %s" % name)

                # Include packages visible to the live importer/resource
                # namespace even when they are not currently imported. Do not
                # import them here; Level 4 owns controlled module imports.
                discovery = self.repl.run_probe(self.repl.module_inventory_probe())
                if not discovery.get("ok"):
                    raise ScannerStateError(
                        "REPL package candidate discovery failed: %s" %
                        discovery.get("error", "unknown error"))
                discovery_data = discovery.get("data") or {}
                candidates = [
                    row for row in discovery_data.get("candidates", [])
                    if row.get("is_package")
                ]
                self._persist_observation(
                    level, "PackageCandidateInventory", "repl-package-candidates",
                    "repl_package_candidates", {
                        "candidate_count": len(candidates),
                        "candidates": candidates,
                        "resource_discovery": discovery_data.get(
                            "resource_discovery", {}),
                        "sys_path": discovery_data.get("sys_path", []),
                    },
                    source={"kind": "live_repl", "runtime": "WoT Python 2.7"})
                summary["observations"] += 1
                summary["records"] += 1
                summary["operations"].append("repl_package_candidates")

            elif level == LEVELS[3]:
                # Passive only: inspect already-loaded modules; never import candidates.
                self.current_task = None
                module_summary = self.scan_module_inventory(
                    max_modules=options.get("max_modules"),
                    import_unloaded=bool(options.get("import_unloaded", False)),
                    max_imports=options.get("max_imports", 0),
                    resume=(bool(options.get("resume", False)) and not bool(options.get("force_full", False))),
                    retry_failed_imports=bool(options.get("retry_failed_imports", True)))
                self.current_task = {"level": level}
                self._persist_observation(
                    level, "ModuleInventorySummary", "loaded-module-inventory",
                    "scan_module_inventory", module_summary)
                summary["observations"] += 1
                summary["records"] += 1
                summary["records"] += int(
                    module_summary.get("persisted", 0) or 0)
                summary["failed_probes"] += int(
                    module_summary.get("failed_probes", 0) or 0)
                summary["persistence_errors"] += int(
                    module_summary.get("persistence_errors", 0) or 0)
                summary["module_summary"] = {
                    key: module_summary.get(key) for key in (
                        "loaded_total", "loaded_scanned", "unloaded_total",
                        "unloaded_imported", "unloaded_failed", "processed",
                        "inventory_complete", "complete", "persisted",
                        "failed_probes", "persistence_errors", "timings")}
                if not module_summary.get("inventory_complete"):
                    # A bounded import batch is a resumable checkpoint, not a
                    # fatal scanner exception. Keep the level PARTIAL so the
                    # Continue action can process the next batch.
                    summary["incomplete"] = True
                    summary["pending_modules"] = int(
                        module_summary.get("remaining", 0) or 0)
                    self._emit(
                        "scan_progress", level=level, percent=98,
                        message="Module batch saved; %d modules remain. Continue to resume." %
                                summary["pending_modules"])

            elif level == LEVELS[4]:
                # On Continue, reuse successful Level 5 baseline inventories.
                # Only failed/missing baseline probes are executed again.
                saved_level5 = {}
                if (options.get("resume") and self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_level5 = self.data_v2.v2_read_resume_checkpoints(level)
                completed_baselines = {
                    row.get("qualified_name")
                    for kind in ("TypeInventory", "ComponentTypes")
                    for row in saved_level5.get(kind, [])
                    if row.get("status") not in ("failed", "unavailable")
                }
                if "engine-types" not in completed_baselines:
                    run_probe("engine_types", "TypeInventory", "engine-types",
                              self.repl.engine_type_probe(
                                  max_classes=options.get("max_classes", 1000),
                                  max_members=options.get("max_members", 1000)), 48)
                if "wot-component-types" not in completed_baselines:
                    run_probe("wot_components", "ComponentTypes",
                              "wot-component-types", self.repl.wot_component_probe(
                                  max_classes=options.get("max_classes", 1000),
                                  max_members=options.get("max_members", 1000)), 72)
                # Reuse Level 2's exact live class pages to create stable class
                # entities at the semantic type level, where local AST classes
                # are stored under the same qualified names.
                if (self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved = self.data_v2.v2_read_resume_checkpoints(LEVELS[1])
                    seen_runtime_classes = {
                        row.get("qualified_name")
                        for row in saved_level5.get("Class", [])
                        if (row.get("data") or {}).get("runtime_confirmed")
                    }
                    for page_row in saved.get("ClassMemberPage", []):
                        page_data = page_row.get("data") or {}
                        target = page_data.get("target")
                        if not target or int(page_data.get("offset", 0) or 0) != 0:
                            continue
                        if target in seen_runtime_classes:
                            continue
                        seen_runtime_classes.add(target)
                        self._persist_observation(
                            level, "Class", target, "runtime_class_inventory",
                            {
                                "target": target,
                                "class_type": page_data.get("class_type"),
                                "bases": page_data.get("bases", []),
                                "mro": page_data.get("mro", []),
                                "total_members": page_data.get("total_members"),
                                "runtime_confirmed": True,
                                "source_level": LEVELS[1],
                            })
                        summary["observations"] += 1
                        summary["records"] += 1
                        summary["operations"].append("runtime_class_inventory")
                # Level 4 may have imported modules that were absent during
                # Level 2. Inspect their module namespaces now, without invoking
                # values, and attach runtime evidence to the same Class entities.
                late_import_modules = []
                if (self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_modules = self.data_v2.v2_read_resume_checkpoints(LEVELS[3])
                    for module_row in saved_modules.get("Module", []):
                        module_data = module_row.get("data") or {}
                        if (module_data.get("scan_phase") in
                                ("unloaded", "dependency_loaded") and
                                module_data.get("import_ok")):
                            module_name = module_data.get("name")
                            if not _level4_module_record_is_runtime_module(module_data):
                                summary["skipped_non_module_candidates"] = (
                                    summary.get("skipped_non_module_candidates", 0) + 1)
                                continue
                            if module_name and module_name not in late_import_modules:
                                late_import_modules.append(str(module_name))
                completed_late_modules = set()
                terminal_late_import_failures = set()
                if (options.get("resume") and self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_pages = self.data_v2.v2_read_resume_checkpoints(LEVELS[4])
                    (completed_late_modules,
                     terminal_late_import_failures) = _level5_resume_module_sets(
                         saved_pages, eligible_modules=late_import_modules)
                # Continue keeps terminal failures visible and diagnoses their
                # import context without importing the failed targets again.
                summary["failed_probes"] += len(terminal_late_import_failures)
                if terminal_late_import_failures:
                    try:
                        _context_result = self.repl.run_probe(
                            self.repl.module_import_context_probe(
                                sorted(terminal_late_import_failures)))
                        summary["import_context_diagnostics"] = (
                            _context_result.get("data")
                            if _context_result.get("ok") else {
                                "error": _context_result.get("error", "diagnostic probe failed")
                            })
                        summary["operations"].append(
                            "late_import_context_diagnostics")
                    except Exception as _context_exc:
                        summary["import_context_diagnostics"] = {
                            "error": repr(_context_exc)}
                        self.logger.exception(
                            "Level 5 import-context diagnostics failed")

                # First pass: inspect each not-yet-classified candidate once.
                late_import_failures = []
                for module_name in late_import_modules:
                    if (module_name in completed_late_modules or
                            module_name in terminal_late_import_failures):
                        continue
                    namespace_offset = 0
                    while True:
                        namespace_result = run_probe(
                            "late_import_module_namespace",
                            "LateImportModuleNamespacePage",
                            module_name + "::globals::%06d" % namespace_offset,
                            self.repl.module_namespace_page_probe(
                                module_name, namespace_offset,
                                options.get("namespace_page_size", 200)),
                            82,
                            status_override=lambda result: (
                                "inspected"
                                if result.get("ok") and
                                isinstance(result.get("data"), dict) and
                                result["data"].get("found") and
                                not result["data"].get("import_error")
                                else "failed"))
                        if not namespace_result.get("ok"):
                            late_import_failures.append((module_name, {
                                "reason": namespace_result.get("error", "REPL probe failed"),
                                "probe_result": namespace_result,
                                "failure_category": "repl_probe_failed",
                                "retryable": False,
                            }))
                            break
                        namespace_data = namespace_result.get("data") or {}
                        if not namespace_data.get("found"):
                            late_import_failures.append((module_name, namespace_data))
                            break
                        for global_row in namespace_data.get("members", []):
                            if not global_row.get("is_class"):
                                continue
                            class_module = global_row.get("class_module") or module_name
                            class_name = global_row.get("class_name") or global_row.get("name")
                            if not class_name:
                                continue
                            qualified_class = str(class_module) + "." + str(class_name)
                            self._persist_observation(
                                level, "Class", qualified_class,
                                "late_import_runtime_class",
                                {
                                    "qualified_name": qualified_class,
                                    "module": str(class_module),
                                    "name": str(class_name),
                                    "lookup_module": module_name,
                                    "lookup_name": global_row.get("name"),
                                    "class_type": global_row.get("type"),
                                    "bases": global_row.get("bases", []),
                                    "mro": global_row.get("mro", []),
                                    "total_members": global_row.get("member_count"),
                                    "runtime_confirmed": True,
                                    "late_import": True,
                                    "source_level": LEVELS[3],
                                })
                            summary["observations"] += 1
                            summary["records"] += 1
                            summary["operations"].append("late_import_runtime_class")
                        next_offset = namespace_data.get("next_offset")
                        if next_offset is None:
                            break
                        if int(next_offset) <= namespace_offset:
                            late_import_failures.append((module_name, {
                                "reason": "namespace pagination did not advance",
                                "next_offset": next_offset,
                                "failure_category": "pagination_not_advancing",
                                "retryable": False,
                            }))
                            break
                        namespace_offset = int(next_offset)

                # Failed imports are terminal for this Continue session. A full
                # Scan lvl 5 explicitly re-evaluates them after client/runtime changes.
                for module_name, failed_data in late_import_failures:
                    import_failure_kind = failed_data.get("import_failure_kind")
                    if not import_failure_kind:
                        if failed_data.get("missing_dependency"):
                            import_failure_kind = "unresolved_import_name"
                        elif failed_data.get("parent_import_errors"):
                            import_failure_kind = "parent_package_import_error"
                        else:
                            import_failure_kind = "target_module_import_error"
                    failure_data = {
                        "operation": "late_import_module_namespace",
                        "module": module_name,
                        "offset": 0,
                        "reason": failed_data.get("import_error") or
                                  failed_data.get("reason") or
                                  failed_data.get("error") or
                                  "module namespace was not found",
                        "import_attempted": failed_data.get("import_attempted"),
                        "import_error": failed_data.get("import_error"),
                        "missing_dependency": failed_data.get("missing_dependency"),
                        "dependency_available": failed_data.get("dependency_available", False),
                        "import_failure_kind": import_failure_kind,
                        "import_resolution_hint": failed_data.get(
                            "import_resolution_hint"),
                        "package_context": failed_data.get("package_context"),
                        "parent_imports": failed_data.get("parent_imports", []),
                        "parent_import_errors": failed_data.get("parent_import_errors", []),
                        "probe_result": failed_data,
                        "failure_category": import_failure_kind,
                        "retryable": False,
                        "terminal_dependency": bool(failed_data.get("missing_dependency")),
                        "retry_attempted": False,
                    }
                    self._persist_observation(
                        level, "FailedProbe",
                        "late-import-namespace:" + str(module_name),
                        "late_import_module_namespace_failed",
                        failure_data, status="failed")
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["failed_probes"] += 1
                    summary["operations"].append(
                        "late_import_module_namespace_failed")
                self._emit("scan_progress", level=level, percent=96,
                           message="Runtime class identities reconciled")

            elif level == LEVELS[5]:
                run_probe("wot_runtime_links", "MemberInventory",
                          "runtime-members", self.repl.wot_runtime_links_probe(
                              max_classes=options.get("max_classes", 1000),
                              max_members=options.get("max_members", 1000)), 72)
                # Promote only members confirmed by both local source and the
                # Level 2 live class-member pages into shared member entities.
                if (self.data_v2 is not None and self._local_member_names and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    self._emit(
                        "scan_progress", level=level, percent=74,
                        message="Loading only Level 2 ClassMemberPage checkpoints")
                    saved_class_pages = self.data_v2.v2_read_resume_checkpoint_type(
                        LEVELS[1], "ClassMemberPage")
                    self._emit(
                        "scan_progress", level=level, percent=78,
                        message="Loaded %d Level 2 class-member pages; reconciling local names" %
                                len(saved_class_pages))
                    seen_live_members = set()
                    matched_pages = 0
                    for page_row in saved_class_pages:
                        page_data = page_row.get("data") or {}
                        target = page_data.get("target")
                        if not target:
                            continue
                        for member in page_data.get("members", []):
                            member_name = member.get("name")
                            if not member_name:
                                continue
                            qualified = str(target) + "." + str(member_name)
                            if (qualified not in self._local_member_names or
                                    qualified in seen_live_members):
                                continue
                            seen_live_members.add(qualified)
                            self._persist_observation(
                                level, "ClassMember", qualified,
                                "runtime_class_member", {
                                    **member,
                                    "owner": target,
                                    "runtime_confirmed": True,
                                    "source_level": LEVELS[1],
                                })
                            summary["observations"] += 1
                            summary["records"] += 1
                            summary["operations"].append("runtime_class_member")
                        matched_pages += 1
                        if matched_pages % 250 == 0:
                            self._emit(
                                "scan_progress", level=level, percent=min(
                                    87, 78 + int(9.0 * matched_pages /
                                                 max(1, len(saved_class_pages)))),
                                message="Reconciled %d/%d Level 2 class-member pages; %d shared members" %
                                        (matched_pages, len(saved_class_pages),
                                         len(seen_live_members)))
                # Inspect all members of classes first loaded by Level 4.
                # Four class targets are paged together to keep REPL responses bounded.
                late_classes = []
                if (self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_classes = self.data_v2.v2_read_resume_checkpoint_type(
                        LEVELS[4], "Class")
                    for class_row in saved_classes:
                        class_data = class_row.get("data") or {}
                        if not class_data.get("late_import"):
                            continue
                        if not class_data.get("lookup_module") or not class_data.get("lookup_name"):
                            continue
                        late_classes.append({
                            "kind": "class",
                            "module": class_data["lookup_module"],
                            "name": class_data["lookup_name"],
                            "target": class_data.get("qualified_name") or class_row.get("qualified_name"),
                            "offset": 0,
                        })
                completed_late_classes = set()
                if (options.get("resume") and self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_member_pages = self.data_v2.v2_read_resume_checkpoint_type(
                        LEVELS[5], "LateImportClassMemberPage")
                    for page_row in saved_member_pages:
                        page_data = page_row.get("data") or {}
                        if page_data.get("next_offset") is None and (
                                page_data.get("found") or page_data.get("reason") in (
                                    "module_not_loaded", "symbol_not_found", "not_class")):
                            completed_late_classes.add(page_data.get("target"))
                pending_late_classes = [
                    target for target in late_classes
                    if target.get("target") not in completed_late_classes
                ]
                late_member_batch = 0
                while pending_late_classes:
                    target_batch = pending_late_classes[:4]
                    del pending_late_classes[:4]
                    batch_result = run_probe(
                        "late_import_class_members",
                        "LateImportClassMemberBatch",
                        "late-import-class-members-%05d" % late_member_batch,
                        self.repl.deep_targets_page_probe(
                            target_batch, limit=200, max_targets=4),
                        88)
                    late_member_batch += 1
                    if not batch_result.get("ok"):
                        continue
                    for member_page in (batch_result.get("data") or {}).get("results", []):
                        target_name = member_page.get("target")
                        if not target_name:
                            target_name = str(member_page.get("module")) + "." + str(
                                member_page.get("name"))
                        page_offset = int(member_page.get("offset", 0) or 0)
                        page_qualified = target_name + "::late-members::%06d" % page_offset
                        self._persist_observation(
                            level, "LateImportClassMemberPage", page_qualified,
                            "late_import_class_member_page", member_page,
                            status="inspected" if member_page.get("found") else "unavailable")
                        summary["observations"] += 1
                        summary["records"] += 1
                        summary["operations"].append("late_import_class_member_page")
                        if not member_page.get("found"):
                            reason = member_page.get("reason") or "probe_unresolved"
                            summary.setdefault("unavailable_classes", {})
                            summary["unavailable_classes"][reason] = (
                                summary["unavailable_classes"].get(reason, 0) + 1)
                            if reason not in (
                                    "module_not_loaded", "symbol_not_found", "not_class"):
                                summary["failed_probes"] += 1
                            continue
                        for member in member_page.get("members", []):
                            member_name = member.get("name")
                            if not member_name:
                                continue
                            qualified_member = str(target_name) + "." + str(member_name)
                            self._persist_observation(
                                level, "ClassMember", qualified_member,
                                "runtime_class_member",
                                {
                                    **member,
                                    "owner": target_name,
                                    "runtime_confirmed": True,
                                    "late_import": True,
                                    "source_level": LEVELS[3],
                                })
                            summary["observations"] += 1
                            summary["records"] += 1
                            summary["operations"].append("runtime_class_member")
                        next_offset = member_page.get("next_offset")
                        if next_offset is not None:
                            if int(next_offset) <= page_offset:
                                summary["failed_probes"] += 1
                            else:
                                next_target = dict(
                                    next((item for item in target_batch
                                          if item.get("target") == target_name), {}))
                                next_target["offset"] = int(next_offset)
                                if next_target:
                                    pending_late_classes.append(next_target)
                self._emit("scan_progress", level=level, percent=96,
                           message="Local and runtime members reconciled")

            elif level == LEVELS[6]:
                summary["coverage"] = (
                    "Existing module-global objects across the current loaded "
                    "module set; no arbitrary heap or GC traversal and no "
                    "property evaluation.")
                loaded_result = self.repl.run_probe(
                    self.repl.loaded_module_names_probe())
                runtime_modules = (
                    list(loaded_result.get("data") or [])
                    if loaded_result.get("ok") else [])
                if not runtime_modules and (
                        self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_inventory = self.data_v2.v2_read_resume_checkpoints(LEVELS[0])
                    for saved_page in sorted(
                            saved_inventory.get("LoadedModulePage", []),
                            key=lambda row: int((row.get("data") or {}).get("page_index", 0))):
                        for module_row in (saved_page.get("data") or {}).get("items", []):
                            module_name = (
                                module_row.get("name") if isinstance(module_row, dict)
                                else module_row)
                            if module_name and module_name not in runtime_modules:
                                runtime_modules.append(str(module_name))
                completed_runtime_modules = set()
                if options.get("resume") and self.data_v2 is not None and hasattr(
                        self.data_v2, "v2_read_resume_checkpoints"):
                    saved_objects = self.data_v2.v2_read_resume_checkpoints(LEVELS[6])
                    for saved_page in saved_objects.get("RuntimeObjectInventory", []):
                        saved_data = saved_page.get("data") or {}
                        if not saved_data.get("truncated"):
                            completed_runtime_modules.update(saved_data.get("modules", []))
                if runtime_modules:
                    self._persist_observation(
                        level, "RuntimeModuleSnapshot", "runtime-loaded-modules",
                        "runtime_module_snapshot",
                        {"module_count": len(runtime_modules),
                         "module_names": runtime_modules})
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append("runtime_module_snapshot")
                    object_batch_counter = [0]

                    def scan_runtime_object_batch(module_batch):
                        batch_number = object_batch_counter[0]
                        object_batch_counter[0] += 1
                        result = run_probe(
                            "runtime_objects", "RuntimeObjectInventory",
                            "runtime-objects:" + str(module_batch[0]) + ":" +
                            str(module_batch[-1]) + ":" + str(len(module_batch)),
                            self.repl.runtime_objects_probe(
                                module_batch, max_modules=len(module_batch),
                                max_objects=options.get(
                                    "max_objects_per_module", 5000)
                                if len(module_batch) == 1 else
                                options.get("max_objects_per_batch", 1000)),
                            min(92, 72 + int(20.0 * (batch_number + 1) /
                                              max(1, (len(runtime_modules) + 19) // 20))))
                        if not result.get("ok"):
                            return
                        data = result.get("data") or {}
                        if data.get("truncated") and len(module_batch) > 1:
                            midpoint = max(1, len(module_batch) // 2)
                            scan_runtime_object_batch(module_batch[:midpoint])
                            scan_runtime_object_batch(module_batch[midpoint:])
                            return
                        if data.get("truncated"):
                            summary["failed_probes"] += 1
                            summary.setdefault("truncated_object_modules", []).append(
                                module_batch[0])
                        else:
                            completed_runtime_modules.update(data.get("modules", []))
                        for object_row in data.get("objects", []):
                            module_name = object_row.get("module")
                            object_name = object_row.get("name")
                            if not module_name or not object_name:
                                continue
                            qualified = str(module_name) + "." + str(object_name)
                            self._persist_observation(
                                level, "RuntimeObject", qualified,
                                "runtime_object_inventory", object_row)
                            summary["observations"] += 1
                            summary["records"] += 1
                            summary["operations"].append("runtime_object_inventory")

                    for offset in range(0, len(runtime_modules), 20):
                        pending = [
                            name for name in runtime_modules[offset:offset + 20]
                            if name not in completed_runtime_modules
                        ]
                        if pending:
                            scan_runtime_object_batch(pending)
                else:
                    run_probe("runtime_objects", "RuntimeObjectInventory",
                              "runtime-objects-default",
                              self.repl.runtime_objects_probe(
                                  max_objects=options.get("max_objects", 1000)), 72)
                run_probe("runtime_health", "RuntimeObjectHealth",
                          "runtime-object-health",
                          self.repl.runtime_health_probe(), 94)

            else:
                summary["coverage"] = (
                    "Loaded Python function code objects and bounded bytecode "
                    "metadata; callables are never executed.")
                loaded_names = []
                # Snapshot the current sys.modules after Level 4 imports; the
                # Level 1 checkpoint is only a fallback because it predates
                # the controlled import sweep.
                loaded_result = self.repl.run_probe(
                    self.repl.loaded_module_names_probe())
                if loaded_result.get("ok"):
                    loaded_names = list(loaded_result.get("data") or [])
                    self._persist_observation(
                        level, "ImplementationModuleSnapshot",
                        "current-loaded-modules", "implementation_module_snapshot",
                        {"module_count": len(loaded_names),
                         "module_names": loaded_names})
                    summary["observations"] += 1
                    summary["records"] += 1
                    summary["operations"].append("implementation_module_snapshot")
                if not loaded_names and (
                        self.data_v2 is not None and
                        hasattr(self.data_v2, "v2_read_resume_checkpoints")):
                    saved_inventory = self.data_v2.v2_read_resume_checkpoints(LEVELS[0])
                    for saved_page in sorted(
                            saved_inventory.get("LoadedModulePage", []),
                            key=lambda row: int((row.get("data") or {}).get("page_index", 0))):
                        for module_row in (saved_page.get("data") or {}).get("items", []):
                            module_name = (
                                module_row.get("name") if isinstance(module_row, dict)
                                else module_row)
                            if module_name and module_name not in loaded_names:
                                loaded_names.append(str(module_name))

                completed_function_modules = set()
                if options.get("resume") and self.data_v2 is not None and hasattr(
                        self.data_v2, "v2_read_resume_checkpoints"):
                    saved_implementations = self.data_v2.v2_read_resume_checkpoints(
                        LEVELS[7])
                    for saved_page in saved_implementations.get(
                            "ImplementationInventory", []):
                        saved_data = saved_page.get("data") or {}
                        if not saved_data.get("truncated"):
                            completed_function_modules.update(
                                saved_data.get("module_names", []))
                batch_counter = [0]
                def scan_implementation_batch(module_batch):
                    batch_number = batch_counter[0]
                    batch_counter[0] += 1
                    label = ("loaded-function-code:" + str(module_batch[0]) + ":" +
                             str(module_batch[-1]) + ":" + str(len(module_batch)))
                    batch_started = time.perf_counter()
                    batch_percent = min(
                        94, 72 + int(22.0 * (batch_number + 1) /
                                     max(1, (len(loaded_names) + 4) // 5)))
                    self._emit(
                        "scan_progress", level=level, percent=batch_percent,
                        message=("Level 8 REPL batch %d: %d modules (%s ... %s); "
                                 "request started" %
                                 (batch_number + 1, len(module_batch),
                                  module_batch[0], module_batch[-1])))
                    result = run_probe(
                        "implementation_inventory",
                        "ImplementationInventory", label,
                        self.repl.implementation_inventory_probe(
                            module_batch, max_modules=max(1, len(module_batch)),
                            max_functions=options.get("max_functions_per_batch", 300)),
                        batch_percent)
                    probe_seconds = time.perf_counter() - batch_started
                    if not result.get("ok"):
                        self._emit(
                            "scan_progress", level=level, percent=batch_percent,
                            message=("Level 8 REPL batch %d failed after %.1f s" %
                                     (batch_number + 1, probe_seconds)))
                        return
                    data = result.get("data") or {}
                    if data.get("truncated") and len(module_batch) > 1:
                        midpoint = max(1, len(module_batch) // 2)
                        scan_implementation_batch(module_batch[:midpoint])
                        scan_implementation_batch(module_batch[midpoint:])
                        return
                    if data.get("truncated"):
                        summary["failed_probes"] += 1
                        summary.setdefault("truncated_modules", []).append(module_batch[0])
                    else:
                        completed_function_modules.update(
                            data.get("module_names", module_batch))
                    functions = data.get("functions", [])
                    persist_started = time.perf_counter()
                    for function_index, function in enumerate(functions, 1):
                        qualified = function.get("name")
                        if not qualified:
                            continue
                        self._persist_observation(
                            level, "Function", qualified,
                            "runtime_function_implementation", function)
                        summary["observations"] += 1
                        summary["records"] += 1
                        summary["operations"].append("runtime_function_implementation")
                        if function_index % 25 == 0 or function_index == len(functions):
                            self._emit(
                                "scan_progress", level=level, percent=batch_percent,
                                message=("Level 8 batch %d: saved %d/%d functions; "
                                         "REPL %.1f s, saving %.1f s" %
                                         (batch_number + 1, function_index,
                                          len(functions), probe_seconds,
                                          time.perf_counter() - persist_started)))

                if loaded_names:
                    for offset in range(0, len(loaded_names), 5):
                        pending = [
                            name for name in loaded_names[offset:offset + 5]
                            if name not in completed_function_modules
                        ]
                        if pending:
                            scan_implementation_batch(pending)
                else:
                    implementation_result = run_probe(
                        "implementation_inventory", "ImplementationInventory",
                        "loaded-function-code",
                        self.repl.implementation_inventory_probe(
                            max_modules=options.get("max_modules", 300),
                            max_functions=options.get("max_functions", 2000)), 94)
                    if implementation_result.get("ok"):
                        for function in (implementation_result.get("data") or {}).get(
                                "functions", []):
                            qualified = function.get("name")
                            if qualified:
                                self._persist_observation(
                                    level, "Function", qualified,
                                    "runtime_function_implementation", function)
                                summary["observations"] += 1
                                summary["records"] += 1
                                summary["operations"].append(
                                    "runtime_function_implementation")
                self._emit("scan_progress", level=level, percent=96,
                           message="Runtime function code objects reconciled")

            summary["operation_counts"] = dict(
                (operation, summary["operations"].count(operation))
                for operation in set(summary["operations"]))
            summary["operations"] = sorted(set(summary["operations"]))
            has_failures = bool(
                summary["failed_probes"] or summary["persistence_errors"]
                or summary.get("incomplete"))
            if refreshing_completed:
                # Refreshing an earlier level invalidates all downstream work.
                # Preserve old evidence, but require sequential revalidation.
                next_level = self._set_refresh_frontier(
                    level, completed=not has_failures)
                if has_failures:
                    self.last_error = (
                        "Refreshed level is incomplete; downstream levels "
                        "must wait until this level is completed.")
                    self._persist_progress(
                        level, "PARTIAL", records=summary["records"],
                        error=self.last_error)
                    terminal_status = "partial"
                else:
                    self._persist_progress(
                        level, "COMPLETE", records=summary["records"])
                    terminal_status = "completed"
            elif has_failures:
                self.level_states[level] = "PARTIAL"
                failed_probes = int(summary.get("failed_probes", 0) or 0)
                persistence_errors = int(summary.get("persistence_errors", 0) or 0)
                pending_modules = int(summary.get("pending_modules", 0) or 0)
                if summary.get("incomplete") and not failed_probes and not persistence_errors:
                    self.last_error = (
                        "Level is incomplete: %d module(s) remain in the "
                        "Level 4 queue. Continue to process the next batch."
                        % pending_modules)
                else:
                    self.last_error = (
                        "Level is partial: %d failed probe(s), %d persistence "
                        "error(s), %d pending module(s)."
                        % (failed_probes, persistence_errors, pending_modules))
                self._persist_progress(
                    level, "PARTIAL", records=summary["records"],
                    error=self.last_error)
                next_level = self.active_level()
                terminal_status = "partial"
            else:
                next_level = self.complete_level(level, True)
                self._persist_progress(level, "COMPLETE",
                                       records=summary["records"])
                terminal_status = "completed"
            summary["complete"] = not has_failures
            summary["refreshed"] = bool(refreshing_completed)
            summary["next_level"] = next_level
            summary["level_status"] = self.level_states[level]
            if has_failures and not refreshing_completed:
                summary["error"] = self.last_error
            self._finish_v2_scan_run(terminal_status, summary)
            summary["status"] = self.status()
            self._emit(
                "scan_progress", level=level,
                percent=100 if not has_failures else 99,
                message="Level completed" if not has_failures else
                        "Level partially completed; retry is available")
            return summary
        except Exception as exc:
            error_text = repr(exc)
            if not refreshing_completed:
                try:
                    self._persist_observation(
                        level, "FailedProbe", "level:" + level,
                        "scan_level_exception",
                        {"error": error_text},
                        status="failed")
                    summary["failed_probes"] += 1
                    summary["observations"] += 1
                    summary["records"] += 1
                except Exception:
                    summary["persistence_errors"] += 1
                    self.logger.exception("Could not persist failed scan evidence")
                new_state = "PARTIAL" if summary["observations"] else "ERROR"
                self.level_states[level] = new_state
                self._persist_progress(
                    level, new_state, records=summary["records"],
                    error=error_text)
            else:
                self.level_states[level] = "COMPLETE"
                self.logger.warning(
                    "Refresh failed for previously completed level %s; "
                    "preserving its completion marker", level)
            self.last_error = error_text
            self.logger.exception("Level scan failed: %s", level)
            summary.update({
                "complete": False,
                "level_status": self.level_states[level],
                "error": error_text,
                "next_level": self.active_level(),
            })
            self._finish_v2_scan_run(
                "partial" if summary["observations"] else "failed",
                summary, error_text)
            summary["status"] = self.status()
            self._emit("error", level=level, operation="scan_level",
                       error=error_text, level_status=self.level_states[level])
            return summary
        finally:
            self.current_task = None
            self.completed_at = time.time()

    def research_target(self, level, target, options=None):
        if level != self.active_level():
            raise ScannerStateError(
                "Research must proceed in order; expected %s, got %s" %
                (self.active_level(), level))
        if self.current_task:
            raise ScannerStateError("Scanner is already busy")
        source = self.repl.build_level_probe(level, target, options)
        self.level_states[level] = "RUNNING"
        self.current_task = {"level": level, "target": target}
        self._emit("progress", level=level, percent=0, target=target)
        try:
            result = self.repl.run_probe(source)
            if not result.get("ok"):
                raise ScannerStateError(result.get("error", "Research failed"))
            self.level_states[level] = "REVIEW"
            self._emit("progress", level=level, percent=100, target=target)
            return result
        except Exception as exc:
            self.level_states[level] = "ERROR"
            self.last_error = repr(exc)
            self.logger.exception("Research failed at %s for %s", level, target)
            self._emit("error", level=level, target=target, error=repr(exc))
            raise
        finally:
            self.current_task = None
            self.completed_at = time.time()

    def persist_result(self, level, record, shard="records.jsonl"):
        if self.data is None and self.data_v2 is None:
            raise ScannerStateError("WOTDATA manager is not attached")
        if level not in LEVELS:
            raise ValueError("Unknown WOTDATA level")
        if not isinstance(record, dict):
            raise TypeError("record must be a dictionary")
        if self.data_v2 is not None:
            if not record.get("record_type") or not record.get("qualified_name"):
                raise ScannerStateError(
                    "WOTDATA v2 persistence requires record_type and qualified_name")
            return self._persist_observation(
                level, record["record_type"], record["qualified_name"],
                record.get("operation", "persist_result"),
                record.get("data") or {},
                status=record.get("status", "discovered"))
        if not record.get("id") and record.get("record_type") and record.get("qualified_name"):
            record = self.data.build_scan_record(
                record["record_type"], record["qualified_name"], level,
                source=record.get("source"), data=record.get("data"),
                relations=record.get("relations"), status=record.get("status", "discovered"))
        return self.data.upsert_record(level, record, shard)

    def _set_refresh_frontier(self, level, completed):
        """After refreshing a completed level, invalidate downstream progression."""
        index = LEVELS.index(level)
        self.level_index = index + 1 if completed else index
        self.level_states[level] = "COMPLETE" if completed else "PARTIAL"
        for downstream in LEVELS[index + 1:]:
            self.level_states[downstream] = "LOCKED"
        next_level = self.active_level()
        if completed and next_level is not None:
            self.level_states[next_level] = "READY"
        return next_level

    def complete_level(self, level, validated):
        if level != self.active_level() or not validated:
            raise ScannerStateError(
                "A level can advance only after validated completion")
        self.level_states[level] = "COMPLETE"
        self.level_index += 1
        next_level = self.active_level()
        if next_level is not None:
            self.level_states[next_level] = "READY"
        self._persist_progress(level, "COMPLETE")
        self._emit("level_completed", level=level, next_level=next_level)
        return next_level

    def retry_level(self):
        level = self.active_level()
        if level is None:
            return None
        if self.level_states[level] in ("ERROR", "PARTIAL"):
            self.level_states[level] = "READY"
            self.last_error = None
            self._persist_progress(level, "READY")
        return level

    def reset_progress(self, confirm=False):
        if not confirm:
            raise ScannerStateError("Progress reset requires explicit confirmation")
        if self.current_task:
            raise ScannerStateError("Cannot reset while scanner is busy")
        self.level_index = 0
        self.level_states = dict((level, "LOCKED") for level in LEVELS)
        self.level_states[LEVELS[0]] = "READY"
        self.last_error = None
        for level in LEVELS:
            self._persist_progress(level, self.level_states[level])
        self._emit("progress_reset")
        return self.status()
