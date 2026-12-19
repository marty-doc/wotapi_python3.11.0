"""Crash-safe checkpointing for bounded autonomous discovery passes."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


def inventory_fingerprint(names):
    payload = json.dumps(sorted(set(names)), ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def load_or_create_state(path, names):
    """Reconcile changed inventories without discarding prior completed work."""
    path = Path(path)
    fingerprint = inventory_fingerprint(names)
    inventory = set(names)
    if path.exists():
        try:
            with path.open("r", encoding="utf-8") as stream:
                old = json.load(stream)
            groups = [old.get("pending", []), old.get("inspected", []),
                      old.get("unavailable", [])]
            flattened = [item for group in groups for item in group]
            valid = (all(isinstance(group, list) for group in groups) and
                     all(isinstance(item, str) for item in flattened) and
                     len(flattened) == len(set(flattened)))
            if valid:
                old_pending, old_inspected, old_unavailable = [set(x) for x in groups]
                known = old_pending | old_inspected | old_unavailable
                # An unavailable module is not completed work. Requeue it on the
                # next Full Scan click while retaining its last-known failure state
                # for progress reporting. It is attempted once per run, not in a
                # tight retry loop; a successful later inspection clears the failure.
                unavailable = old_unavailable & inventory
                pending = (old_pending & inventory) | unavailable | (inventory - known)
                inspected = old_inspected & inventory
                inspected.difference_update(unavailable)
                return {
                    "inventory_fingerprint": fingerprint,
                    "pending": sorted(pending), "inspected": sorted(inspected),
                    "unavailable": sorted(unavailable),
                    "completed": not pending and not unavailable,
                    "previous_inventory_fingerprint": old.get("inventory_fingerprint"),
                    "inventory_reconciled": old.get("inventory_fingerprint") != fingerprint,
                }
        except (OSError, ValueError, TypeError, AttributeError):
            pass
    return {
        "inventory_fingerprint": fingerprint, "pending": sorted(inventory),
        "inspected": [], "unavailable": [], "completed": False,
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
