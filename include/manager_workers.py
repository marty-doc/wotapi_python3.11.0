"""Dedicated process entry points for the scanner and WOTDATA managers.

Each manager owns its service instance in a separate process. Tk widgets and
GUI objects never cross the process boundary.
"""
import json
import logging
import queue
from pathlib import Path
import time
import traceback

from .manager_protocol import worker_loop, make_message, validate_message
from .wotdata_v2_manager import WOTDataV2Manager
from .wotdata_v2_scanner import WOTDataV2ScannerWriter
from .wotscaner_manager import WoTScannerManager
from .repl_tcp_transport import TCPREPLTransport


DATA_OPERATIONS = frozenset((
    "v2_start_scan_run", "v2_finish_scan_run", "v2_store_observation",
    "v2_read_progress", "v2_write_progress", "v2_group_counts",
    "v2_read_page_by_type_cursor", "v2_read_resume_checkpoints",
    "v2_read_resume_checkpoint_type",
))


def _logger(name):
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(
            "%(asctime)s %(levelname)s [%(name)s] %(message)s"))
        logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    return logger


def data_manager_worker(inbox, outbox, root, scanner_reply_queue=None):
    """Own the one unified WOTDATA v2 root in a single-writer process."""
    logger = _logger("wotapi.data.worker")
    v2_path = Path(root).resolve()
    v2_path.mkdir(parents=True, exist_ok=True)
    manifest_path = v2_path / "manifest.json"
    if not manifest_path.exists():
        manifest_path.write_text(json.dumps({
            "format": "WOTDATA", "format_version": 2,
            "schema_version": 1, "max_file_size_bytes": 99000000
        }, indent=2) + "\n", encoding="utf-8")
    v2_manager = WOTDataV2Manager(v2_path)
    v2_writer = WOTDataV2ScannerWriter(v2_manager)

    def handle(kind, payload):
        if kind == "HEALTH":
            return {"root": str(v2_path), "format_version": 2,
                    "valid": v2_manager.validate_files().get("valid", False)}
        if kind == "INITIALIZE":
            return {"initialized": True, "root": str(v2_path)}
        if kind != "CALL":
            raise ValueError("Unsupported data-manager command: %s" % kind)
        operation = payload.get("operation")
        if operation not in DATA_OPERATIONS:
            raise ValueError("Data operation is not allowed: %s" % operation)
        args = payload.get("args", [])
        kwargs = payload.get("kwargs", {})
        if not isinstance(args, list) or not isinstance(kwargs, dict):
            raise TypeError("CALL args must be a list and kwargs a dictionary")
        if operation == "v2_start_scan_run":
            return v2_writer.start_run(*args, **kwargs)
        if operation == "v2_finish_scan_run":
            return v2_writer.finish_run(*args, **kwargs)
        if operation == "v2_store_observation":
            return v2_writer.store_observation(*args, **kwargs)
        if operation == "v2_read_progress":
            return v2_writer.read_progress(*args, **kwargs)
        if operation == "v2_write_progress":
            return v2_writer.write_progress(*args, **kwargs)
        if operation == "v2_group_counts":
            return v2_writer.group_counts(*args, **kwargs)
        if operation == "v2_read_page_by_type_cursor":
            return v2_writer.read_page_by_type_cursor(*args, **kwargs)
        if operation == "v2_read_resume_checkpoints":
            return v2_writer.read_resume_checkpoints(*args, **kwargs)
        if operation == "v2_read_resume_checkpoint_type":
            return v2_writer.read_resume_checkpoint_type(*args, **kwargs)
        raise ValueError(
            "Legacy WOTDATA operation is disabled in the unified database: %s"
            % operation
        )

    try:
        running = True
        last_heartbeat = 0.0
        while running:
            now = time.time()
            if now - last_heartbeat >= 2.0:
                outbox.put(make_message(
                    "HEARTBEAT", payload={"state": "RUNNING"},
                    component="wotdata_manager"))
                last_heartbeat = now
            try:
                message = inbox.get(timeout=0.25)
            except queue.Empty:
                continue
            request_id = None
            reply_queue = outbox
            try:
                message = validate_message(message)
                request_id = message["id"]
                if message["kind"] == "SHUTDOWN":
                    outbox.put(make_message(
                        "RESULT", request_id, {"result": {"stopped": True}},
                        "wotdata_manager"))
                    running = False
                    continue
                if message["kind"] == "SCANNER_CALL":
                    if scanner_reply_queue is None:
                        raise RuntimeError("Scanner persistence channel is unavailable")
                    reply_queue = scanner_reply_queue
                    result = handle("CALL", message["payload"])
                else:
                    result = handle(message["kind"], message["payload"])
                reply_queue.put(make_message(
                    "RESULT", request_id, {"result": result},
                    "wotdata_manager"))
            except BaseException as exc:
                reply_queue.put(make_message(
                    "ERROR", request_id,
                    {"error": repr(exc), "traceback": traceback.format_exc()},
                    "wotdata_manager"))
    finally:
        v2_manager.close()


class ScannerDataProxy:
    """Synchronous, serialized RPC bridge from scanner to the data process."""
    def __init__(self, inbox, reply_queue, timeout=120.0):
        self.inbox = inbox
        self.reply_queue = reply_queue
        self.timeout = float(timeout)

    def __getattr__(self, operation):
        if operation.startswith("_") or operation not in DATA_OPERATIONS:
            raise AttributeError(operation)

        def invoke(*args, **kwargs):
            message = make_message("SCANNER_CALL", payload={
                "operation": operation, "args": list(args), "kwargs": kwargs
            }, component="wotscaner_manager")
            self.inbox.put(message)
            deadline = time.time() + (max(self.timeout, 600.0) if operation == "v2_read_resume_checkpoints" else self.timeout)
            while True:
                remaining = deadline - time.time()
                if remaining <= 0:
                    raise TimeoutError("WOTDATA RPC timed out: %s" % operation)
                try:
                    response = self.reply_queue.get(timeout=min(0.25, remaining))
                except queue.Empty:
                    continue
                response = validate_message(response)
                if response.get("id") != message["id"]:
                    continue
                payload = response.get("payload", {})
                if response.get("kind") == "ERROR":
                    raise RuntimeError("WOTDATA %s: %s" % (
                        operation, payload.get("error", "worker error")))
                if response.get("kind") != "RESULT":
                    raise RuntimeError("Unexpected WOTDATA response")
                return payload.get("result")
        return invoke


def scanner_manager_worker(inbox, outbox, host="127.0.0.1", port=2222,
                           connect_timeout=5.0, data_inbox=None,
                           data_reply_queue=None, local_res_root=None):
    """Own the REPL socket and scanner in a separate process."""
    logger = _logger("wotapi.scanner.worker")
    transport = TCPREPLTransport(host, port, connect_timeout)
    data_proxy = (ScannerDataProxy(data_inbox, data_reply_queue, timeout=10.0)
                  if data_inbox is not None and data_reply_queue is not None
                  else None)

    # The data-manager process starts independently and may spend time
    # rebuilding its index before it can answer RPC requests.  Do not create
    # the scanner with its default Level 1 state while that startup is in
    # progress: the first failed read would otherwise be treated as an empty
    # progression and never retried during this process lifetime.
    if data_proxy is not None:
        startup_deadline = time.time() + 300.0
        last_startup_log = 0.0
        while True:
            try:
                data_proxy.v2_read_progress()
                logger.info("WOTDATA v2 manager is ready; scanner progression can be restored")
                break
            except Exception:
                now = time.time()
                if now >= startup_deadline:
                    logger.exception(
                        "WOTDATA v2 manager did not become ready; scanner startup aborted")
                    raise RuntimeError(
                        "WOTDATA manager did not become ready within 300 seconds")
                if now - last_startup_log >= 10.0:
                    logger.warning(
                        "Waiting for WOTDATA v2 manager startup before restoring scan progression")
                    last_startup_log = now
                time.sleep(1.0)

    def scanner_event(event):
        outbox.put(make_message(
            "EVENT", payload=event, component="wotscaner_manager"))

    manager = WoTScannerManager(
        data_manager=None, data_v2_manager=data_proxy, logger=logger,
        event_callback=scanner_event, local_res_root=local_res_root)

    def handle(kind, payload):
        if kind in ("HEALTH", "STATUS"):
            return manager.status()
        if kind == "CONNECT":
            hello = transport.connect()
            manager.set_transport(transport)
            return {"connected": True, "hello": hello, "status": manager.status()}
        if kind == "DISCONNECT":
            transport.disconnect()
            manager.set_transport(None)
            return {"connected": False}
        if kind == "BASELINE":
            return manager.baseline_inventory()
        if kind == "CAPTURE_MODULES":
            return manager.capture_loaded_modules()
        if kind == "SCAN_MODULES":
            return manager.scan_module_inventory(
                payload.get("max_modules"),
                bool(payload.get("import_unloaded", False)),
                payload.get("max_imports", 0),
                bool(payload.get("resume", False)),
                bool(payload.get("retry_failed_imports", False)))
        if kind == "IMPORT_ONE":
            return manager.import_one(payload.get("module"))
        if kind == "NATIVE_MODULE":
            return manager.run_probe(
                manager.repl.native_module_probe(payload.get("module")),
                "native_module")
        if kind == "DESCRIPTOR":
            return manager.run_probe(
                manager.repl.descriptor_probe(payload.get("target")),
                "descriptor")
        if kind == "FUNCTION_DETAIL":
            return manager.run_probe(
                manager.repl.function_detail_probe(
                    payload.get("target"), payload.get("include_bytecode", True)),
                "function_detail")
        if kind == "RESOURCE_PAGE":
            return manager.run_probe(
                manager.repl.resource_directory_probe(
                    payload.get("directory", ""), payload.get("offset", 0),
                    payload.get("limit", 200)),
                "resource_page")
        if kind == "IMPORT_SYSTEM":
            return manager.run_probe(
                manager.repl.import_system_probe(payload.get("max_cache", 500)),
                "import_system")
        if kind == "RUNTIME_HEALTH":
            return manager.run_probe(
                manager.repl.runtime_health_probe(), "runtime_health")
        if kind == "ENGINE_API":
            return manager.run_probe(
                manager.repl.engine_api_probe(), "engine_api")
        if kind == "RESOURCE_API":
            return manager.run_probe(
                manager.repl.resource_api_probe(), "resource_api")
        if kind == "ENGINE_TYPES":
            return manager.run_probe(
                manager.repl.engine_type_probe(
                    payload.get("modules"), payload.get("max_classes", 300),
                    payload.get("max_members", 300)), "engine_types")
        if kind == "ENGINE_REGISTRIES":
            return manager.run_probe(
                manager.repl.engine_registry_probe(
                    payload.get("max_modules", 300),
                    payload.get("max_names", 250)), "engine_registries")
        if kind == "WOT_COMPONENTS":
            return manager.run_probe(
                manager.repl.wot_component_probe(
                    payload.get("modules"), payload.get("max_modules", 40),
                    payload.get("max_classes", 500),
                    payload.get("max_members", 400),
                    payload.get("max_globals", 200),
                    payload.get("max_values", 300)), "wot_components")
        if kind == "WOT_RUNTIME_LINKS":
            return manager.run_probe(
                manager.repl.wot_runtime_links_probe(
                    payload.get("modules"), payload.get("max_modules", 30),
                    payload.get("max_classes", 400),
                    payload.get("max_members", 300),
                    payload.get("max_globals", 300),
                    payload.get("max_items", 100)), "wot_runtime_links")
        if kind == "PACKED_DISCOVER":
            return manager.discover_packed_sections()
        if kind == "PACKED_INSPECT":
            return manager.inspect_packed_section(
                payload.get("target"), payload.get("max_items", 1000),
                payload.get("max_depth", 5), payload.get("include_binary", False))
        if kind == "PROBE":
            return manager.run_probe(payload.get("source", ""),
                                     payload.get("operation", "custom"))
        if kind == "SCAN_LEVEL":
            return manager.scan_level(
                payload.get("level"), payload.get("options"))
        if kind == "RESEARCH":
            return manager.research_target(
                payload.get("level"), payload.get("target"),
                payload.get("options"))
        if kind == "COMPLETE_LEVEL":
            return {"next_level": manager.complete_level(
                payload.get("level"), bool(payload.get("validated")))}
        if kind == "RETRY_LEVEL":
            return {"active_level": manager.retry_level()}
        if kind == "RESET_PROGRESS":
            return manager.reset_progress(confirm=bool(payload.get("confirm")))
        raise ValueError("Unsupported scanner command: %s" % kind)

    try:
        worker_loop(inbox, outbox, handle, component="wotscaner_manager")
    finally:
        transport.disconnect()
