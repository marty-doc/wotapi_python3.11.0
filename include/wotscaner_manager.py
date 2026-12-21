"""Sequential coordinator for the eight WoT research levels."""
import logging
import time

from .wotscaner_manager_tool import REPLTools
from .wotdata_manager_tool import LEVELS


class ScannerStateError(RuntimeError):
    pass


class WoTScannerManager:
    """Own scan progression, validation, REPL serialization and result handoff."""

    def __init__(self, data_manager=None, repl_tools=None, logger=None,
                 event_callback=None):
        self.data = data_manager
        self.repl = repl_tools or REPLTools()
        self.logger = logger or logging.getLogger("wotapi.scanner")
        self.event_callback = event_callback
        self.level_index = 0
        self.level_states = dict((level, "LOCKED") for level in LEVELS)
        self.level_states[LEVELS[0]] = "READY"
        self.current_task = None
        self.last_error = None
        self.started_at = None
        self.completed_at = None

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
                     ("ERROR" if self.last_error else "IDLE"),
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
        result = self.repl.run_probe(self.repl.import_probe(module_name))
        if not result.get("ok"):
            raise ScannerStateError(result.get("error", "Module import probe failed"))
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
        if self.data is None:
            raise ScannerStateError("WOTDATA manager is not attached")
        if level not in LEVELS:
            raise ValueError("Unknown WOTDATA level")
        return self.data.append_record(level, record, shard)

    def complete_level(self, level, validated):
        if level != self.active_level() or not validated:
            raise ScannerStateError(
                "A level can advance only after validated completion")
        self.level_states[level] = "COMPLETE"
        self.level_index += 1
        next_level = self.active_level()
        if next_level is not None:
            self.level_states[next_level] = "READY"
        self._emit("level_completed", level=level, next_level=next_level)
        return next_level

    def retry_level(self):
        level = self.active_level()
        if level is None:
            return None
        if self.level_states[level] == "ERROR":
            self.level_states[level] = "READY"
            self.last_error = None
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
        self._emit("progress_reset")
        return self.status()
