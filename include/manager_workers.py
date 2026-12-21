"""Dedicated process entry points for the scanner and WOTDATA managers.

Each manager owns its service instance in a separate process. Tk widgets and
GUI objects never cross the process boundary.
"""
import logging

from .manager_protocol import worker_loop
from .wotdata_manager import WOTDataManager
from .wotscaner_manager import WoTScannerManager
from .repl_tcp_transport import TCPREPLTransport


DATA_OPERATIONS = frozenset((
    "counts", "stats", "read_page", "read_page_by_type",
    "read_page_by_type_cursor", "append_record", "append_records",
    "write_document", "read_document", "search", "get_record",
    "update_record", "delete_record", "find_related", "validate",
    "rebuild_indexes", "export_jsonl", "import_jsonl", "group_counts",
    "health", "upsert_record", "find_duplicates", "remove_document",
    "build_scan_record", "add_relation", "find_by_relation",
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


def data_manager_worker(inbox, outbox, root):
    """Own WOTDATA in one process and expose an explicit operation allowlist."""
    logger = _logger("wotapi.data.worker")
    manager = WOTDataManager(root, logger=logger)
    manager.initialize()

    def handle(kind, payload):
        if kind == "HEALTH":
            return manager.health()
        if kind == "INITIALIZE":
            return manager.initialize()
        if kind != "CALL":
            raise ValueError("Unsupported data-manager command: %s" % kind)
        operation = payload.get("operation")
        if operation not in DATA_OPERATIONS:
            raise ValueError("Data operation is not allowed: %s" % operation)
        args = payload.get("args", [])
        kwargs = payload.get("kwargs", {})
        if not isinstance(args, list) or not isinstance(kwargs, dict):
            raise TypeError("CALL args must be a list and kwargs a dictionary")
        return getattr(manager, operation)(*args, **kwargs)

    try:
        worker_loop(inbox, outbox, handle, component="wotdata_manager")
    finally:
        manager.close()


def scanner_manager_worker(inbox, outbox, host="127.0.0.1", port=2222,
                           connect_timeout=5.0):
    """Own the REPL socket and scanner in a separate process."""
    logger = _logger("wotapi.scanner.worker")
    transport = TCPREPLTransport(host, port, connect_timeout)
    manager = WoTScannerManager(logger=logger)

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
            return manager.scan_module_inventory(payload.get("max_modules"))
        if kind == "IMPORT_ONE":
            return manager.import_one(payload.get("module"))
        if kind == "PACKED_DISCOVER":
            return manager.discover_packed_sections()
        if kind == "PACKED_INSPECT":
            return manager.inspect_packed_section(
                payload.get("target"), payload.get("max_items", 1000),
                payload.get("max_depth", 5), payload.get("include_binary", False))
        if kind == "PROBE":
            return manager.run_probe(payload.get("source", ""),
                                     payload.get("operation", "custom"))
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
