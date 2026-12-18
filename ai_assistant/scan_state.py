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
    path = Path(path)
    fingerprint = inventory_fingerprint(names)
    if path.exists():
        try:
            with path.open("r", encoding="utf-8") as stream:
                state = json.load(stream)
            if state.get("inventory_fingerprint") == fingerprint:
                pending = state.get("pending", [])
                inspected = state.get("inspected", [])
                unavailable = state.get("unavailable", [])
                inventory = set(names)
                groups = (pending, inspected, unavailable)
                flattened = [item for group in groups for item in group]
                valid_groups = (
                    all(isinstance(value, list) for value in groups) and
                    all(isinstance(x, str) for x in flattened) and
                    len(flattened) == len(set(flattened)) and
                    set(flattened) == inventory
                )
                if valid_groups:
                    return {
                        "inventory_fingerprint": fingerprint,
                        "pending": pending, "inspected": inspected,
                        "unavailable": unavailable,
                        "completed": bool(state.get("completed", False)),
                    }
        except (OSError, ValueError, TypeError, AttributeError):
            pass
    return {
        "inventory_fingerprint": fingerprint,
        "pending": list(names), "inspected": [], "unavailable": [],
        "completed": False,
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
