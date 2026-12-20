"""Crash-safe checkpointing for bounded autonomous discovery passes."""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path


def inventory_fingerprint(names):
    payload = json.dumps(sorted(set(names)), ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()



def classify_failure(error):
    """Map raw REPL errors to stable, non-authoritative diagnostic categories."""
    message = str(error or "").lower()
    if "inspection status: not_loaded" in message or "status=not_loaded" in message:
        return "not_loaded_at_inspection"
    if "inspection status: non_module" in message or "status=non_module" in message:
        return "non_module_binding"
    if "timeout" in message or "timed out" in message:
        return "timeout"
    if any(token in message for token in (
        "member_descriptor", "getset_descriptor", "descriptor",
        "__dict__", "has no attribute '__getitem__'",
    )):
        return "descriptor_introspection"
    if any(token in message for token in (
        "memoryerror", "unable to alloc", "can't start new thread",
        "resource temporarily unavailable",
    )):
        return "runtime_resource_limit"
    if any(token in message for token in (
        "connection", "socket", "eof", "broken pipe", "repl",
        "empty stdout", "protocol",
    )):
        return "repl_transport_or_protocol"
    if any(token in message for token in (
        "importerror", "modulenotfounderror", "no module named",
    )):
        return "import_or_module_unavailable"
    return "inspection_error"


def record_failure(state, module_name, error, inspection_depth="deep"):
    """Persist bounded diagnostics for one failed module inspection."""
    details = state.setdefault("failure_details", {})
    if not isinstance(details, dict):
        details = {}
        state["failure_details"] = details
    previous = details.get(module_name, {})
    if not isinstance(previous, dict):
        previous = {}
    message = str(error or "Unknown module inspection failure")[:2000]
    try:
        previous_attempts = max(0, int(previous.get("attempt_count", 0) or 0))
    except (TypeError, ValueError, OverflowError):
        previous_attempts = 0
    details[module_name] = {
        "error": message,
        "failure_kind": classify_failure(message),
        "inspection_depth": str(inspection_depth or "deep")[:32],
        "attempt_count": previous_attempts + 1,
        "last_attempt_at": datetime.now(timezone.utc).isoformat(),
    }


def clear_failure(state, module_name):
    """Remove stale failure diagnostics after a successful inspection."""
    details = state.get("failure_details")
    if isinstance(details, dict):
        details.pop(module_name, None)


def load_or_create_state(path, names):
    """Reconcile changed inventories without discarding prior completed work."""
    path = Path(path)
    fingerprint = inventory_fingerprint(names)
    inventory = set(names)
    if path.exists():
        try:
            with path.open("r", encoding="utf-8") as stream:
                old = json.load(stream)
            groups = [
                old.get("pending", []), old.get("inspected", []),
                old.get("unavailable", []), old.get("not_loaded", []),
                old.get("non_module", []),
            ]
            flattened = [item for group in groups for item in group]
            valid = (
                all(isinstance(group, list) for group in groups)
                and all(isinstance(item, str) for item in flattened)
                and len(flattened) == len(set(flattened))
            )
            if valid:
                (old_pending, old_inspected, old_unavailable,
                 old_not_loaded, old_non_module) = [set(group) for group in groups]
                old_details = old.get("failure_details", {})
                if not isinstance(old_details, dict):
                    old_details = {}
                # Migrate legacy checkpoints that stored not_loaded observations
                # in unavailable and tagged them in failure_details.
                legacy_not_loaded = {
                    name for name in old_unavailable
                    if isinstance(old_details.get(name), dict)
                    and old_details[name].get("failure_kind") == "not_loaded_at_inspection"
                }
                old_unavailable.difference_update(legacy_not_loaded)
                old_not_loaded.update(legacy_not_loaded)
                known = (
                    old_pending | old_inspected | old_unavailable
                    | old_not_loaded | old_non_module
                )
                unavailable = old_unavailable & inventory
                not_loaded = old_not_loaded & inventory
                non_module = old_non_module & inventory
                inventory_changed = old.get("inventory_fingerprint") != fingerprint
                retry_not_loaded = not_loaded if inventory_changed else set()
                retry_non_module = non_module if inventory_changed else set()
                pending = (
                    (old_pending & inventory) | unavailable
                    | retry_not_loaded | retry_non_module | (inventory - known)
                )
                not_loaded.difference_update(retry_not_loaded)
                non_module.difference_update(retry_non_module)
                inspected = old_inspected & inventory
                inspected.difference_update(
                    unavailable | retry_not_loaded | retry_non_module
                )
                failure_details = {
                    name: detail for name, detail in old_details.items()
                    if name in unavailable and isinstance(detail, dict)
                }
                return {
                    "inventory_fingerprint": fingerprint,
                    "pending": sorted(pending),
                    "inspected": sorted(inspected),
                    "unavailable": sorted(unavailable),
                    "not_loaded": sorted(not_loaded),
                    "non_module": sorted(non_module),
                    "failure_details": failure_details,
                    "inventory_truncated": bool(old.get("inventory_truncated", False)),
                    "completed": not pending and not unavailable and not not_loaded,
                    "previous_inventory_fingerprint": old.get("inventory_fingerprint"),
                    "inventory_reconciled": inventory_changed,
                }
        except (OSError, ValueError, TypeError, AttributeError):
            pass
    return {
        "inventory_fingerprint": fingerprint,
        "pending": sorted(inventory),
        "inspected": [],
        "unavailable": [],
        "not_loaded": [],
        "non_module": [],
        "failure_details": {},
        "inventory_truncated": False,
        "completed": False,
        "inventory_reconciled": False,
    }


def save_state(path, state):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf-8") as stream:
        json.dump(state, stream, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(str(temp), str(path))


def summarize_failures(state, sample_limit=3):
    """Return a compact, deterministic failure summary without dumping raw errors."""
    details = state.get("failure_details", {})
    if not isinstance(details, dict):
        details = {}
    counts = {}
    samples = {}
    for name, detail in details.items():
        if not isinstance(name, str) or not isinstance(detail, dict):
            continue
        kind = detail.get("failure_kind", "unknown")
        if not isinstance(kind, str) or not kind:
            kind = "unknown"
        counts[kind] = counts.get(kind, 0) + 1
        bucket = samples.setdefault(kind, [])
        if len(bucket) < max(0, int(sample_limit)):
            bucket.append(name)
    return {
        "total": sum(counts.values()),
        "by_kind": dict(sorted(counts.items())),
        "samples": {kind: sorted(names) for kind, names in sorted(samples.items())},
    }
