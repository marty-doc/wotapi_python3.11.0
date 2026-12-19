"""Validation for structured metadata emitted by the fixed lvl2 REPL probe."""
from __future__ import annotations

import json

MARKER = "WOT_NATIVE_JSON:"
ALLOWED_MODULES = frozenset(
    ("BigWorld", "ResMgr", "Math", "GUI", "Keys", "WorldEditor")
)


def _strings(value, limit=None):
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, str)]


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
            for symbol in raw_symbols:
                if not isinstance(symbol, dict):
                    continue
                symbol_name = symbol.get("name")
                if not isinstance(symbol_name, str):
                    continue
                symbols.append({
                    "name": symbol_name,
                    "kind": str(symbol.get("kind", "")),
                    "callable": bool(symbol.get("callable", False)),
                    "bases": _strings(symbol.get("bases", []), 12),
                    "members": _strings(symbol.get("members", []), 60),
                })
        member_details = []
        for symbol in symbols:
            raw_details = next((entry.get("member_details", [])
                                for entry in item.get("symbols", [])
                                if isinstance(entry, dict) and entry.get("name") == symbol["name"]), [])
            if isinstance(raw_details, list):
                for member in raw_details:
                    if not isinstance(member, dict) or not isinstance(member.get("name"), str):
                        continue
                    member_details.append({
                        "owner": symbol["name"],
                        "name": member["name"],
                        "kind": str(member.get("kind", "")),
                        "callable": bool(member.get("callable", False)),
                        "doc": str(member.get("doc", "")),
                        "is_property": bool(member.get("is_property", False)),
                        "getter": bool(member.get("getter", False)),
                        "setter": bool(member.get("setter", False)),
                        "getter_type": str(member.get("getter_type") or ""),
                        "setter_type": str(member.get("setter_type") or ""),
                        "getter_doc": str(member.get("getter_doc", "")),
                        "setter_doc": str(member.get("setter_doc", "")),
                        "filename": str(member.get("filename") or ""),
                        "firstlineno": member.get("firstlineno"),
                        "code_names": _strings(member.get("code_names", []), 80),
                        "code_flags": member.get("code_flags"),
                        "bytecode_length": member.get("bytecode_length"),
                    })
        for symbol in symbols:
            raw_symbol = next((entry for entry in item.get("symbols", [])
                               if isinstance(entry, dict) and entry.get("name") == symbol["name"]), {})
            symbol["doc"] = str(raw_symbol.get("doc", ""))
            symbol["mro"] = _strings(raw_symbol.get("mro", []), 16)
            symbol["filename"] = str(raw_symbol.get("filename") or "")
            symbol["firstlineno"] = raw_symbol.get("firstlineno")
            symbol["argcount"] = raw_symbol.get("argcount")
            symbol["args"] = _strings(raw_symbol.get("args", []), 32)
            symbol["code_names"] = _strings(raw_symbol.get("code_names", []), 80)
            symbol["code_flags"] = raw_symbol.get("code_flags")
            symbol["bytecode_length"] = raw_symbol.get("bytecode_length")
        result.append({
            "module": name,
            "loaded": bool(item.get("loaded", False)),
            "file": (item.get("file")
                     if isinstance(item.get("file"), str) else None),
            "doc": (item.get("doc")
                    if isinstance(item.get("doc"), str) else ""),
            "symbols": symbols,
            "member_details": member_details,
        })
    return result
