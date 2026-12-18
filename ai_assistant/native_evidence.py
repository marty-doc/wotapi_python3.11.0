"""Validation for structured metadata emitted by the fixed lvl2 REPL probe."""
from __future__ import annotations

import json

MARKER = "WOT_NATIVE_JSON:"
ALLOWED_MODULES = frozenset(
    ("BigWorld", "ResMgr", "Math", "GUI", "Keys", "WorldEditor")
)


def _strings(value, limit):
    if not isinstance(value, list):
        return []
    return [item[:200] for item in value[:limit] if isinstance(item, str)]


def parse_native_probe(response):
    """Return bounded, schema-checked rows; never infer missing module data."""
    text = (response or "").strip()
    marker_at = text.rfind(MARKER)
    if marker_at < 0:
        return []
    payload = text[marker_at + len(MARKER):].strip()
    try:
        rows = json.loads(payload)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid WOT_NATIVE_JSON payload: " + str(exc)) from exc
    if not isinstance(rows, list):
        raise ValueError("WOT_NATIVE_JSON payload must be a list")

    result, seen = [], set()
    for item in rows:
        if not isinstance(item, dict):
            continue
        name = item.get("module")
        if not isinstance(name, str) or name not in ALLOWED_MODULES or name in seen:
            continue
        seen.add(name)
        symbols = []
        raw_symbols = item.get("symbols", [])
        if isinstance(raw_symbols, list):
            for symbol in raw_symbols[:160]:
                if not isinstance(symbol, dict):
                    continue
                symbol_name = symbol.get("name")
                if not isinstance(symbol_name, str):
                    continue
                symbols.append({
                    "name": symbol_name[:200],
                    "kind": str(symbol.get("kind", ""))[:80],
                    "callable": bool(symbol.get("callable", False)),
                    "bases": _strings(symbol.get("bases", []), 12),
                    "members": _strings(symbol.get("members", []), 60),
                })
        result.append({
            "module": name,
            "loaded": bool(item.get("loaded", False)),
            "file": (item.get("file")[:1000]
                     if isinstance(item.get("file"), str) else None),
            "doc": (item.get("doc")[:500]
                    if isinstance(item.get("doc"), str) else ""),
            "symbols": symbols,
        })
    return result
