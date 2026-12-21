"""Separate, provenance-aware inventories for builtin and loaded modules."""
from __future__ import annotations
import ast
import json
import re

_NAME_PART = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")

def _valid_name(value):
    return isinstance(value, str) and bool(value) and all(_NAME_PART.match(part) for part in value.split("."))

def _unique_names(values):
    result, seen = [], set()
    for value in values if isinstance(values, (list, tuple, set)) else ():
        if _valid_name(value) and value not in seen:
            seen.add(value)
            result.append(value)
    return sorted(result)

def parse_builtin_module_names(response):
    """Parse the lvl3 literal metadata without importing or invoking modules."""
    raw = (response or "").strip()
    if not raw or raw == "OK":
        raise ValueError("Empty Python runtime response; builtin inventory unavailable")
    data = None
    for parser in (json.loads, ast.literal_eval):
        try:
            data = parser(raw)
            break
        except (TypeError, ValueError, SyntaxError):
            pass
    if not isinstance(data, dict) or not isinstance(data.get("builtin_names"), (list, tuple)):
        raise ValueError("Python runtime metadata has no valid builtin_names list")
    return _unique_names(data["builtin_names"])

def build_module_inventories(builtin_names, loaded_names):
    """Keep source inventories independent; expose their intersection separately."""
    builtin, loaded = _unique_names(builtin_names), _unique_names(loaded_names)
    builtin_set, loaded_set = set(builtin), set(loaded)
    return {
        "builtin": {"source": "sys.builtin_module_names",
                    "classification": "builtin_available; native implementation not inferred",
                    "modules": builtin, "imports_performed": False},
        "loaded": {"source": "sys.modules",
                   "classification": "present_in_live_runtime_module_cache",
                   "modules": loaded, "imports_performed": False},
        "overlap": {"source": "intersection(sys.builtin_module_names, sys.modules)",
                    "modules": sorted(builtin_set.intersection(loaded_set)),
                    "builtin_only_count": len(builtin_set - loaded_set),
                    "loaded_only_count": len(loaded_set - builtin_set)}
    }
