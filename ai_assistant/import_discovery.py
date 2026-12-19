"""Controlled, one-at-a-time imports for modules discovered by the live WoT REPL.

This module only builds a fixed import wrapper. Candidate names are validated and
quoted as data; callers never execute model-generated source.
"""
from __future__ import annotations

import ast
import json
import re

_PART = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
IMPORT_MARKER = "WOT_IMPORT_JSON:"
MAX_CANDIDATE_NAME = 240


def valid_module_name(name):
    return (isinstance(name, str) and 0 < len(name) <= MAX_CANDIDATE_NAME
            and all(_PART.match(part) for part in name.split(".")))


def merge_candidate_names(*groups):
    """Stable de-duplication of validated module names."""
    result, seen = [], set()
    for group in groups:
        if not isinstance(group, (list, tuple)):
            continue
        for name in group:
            if valid_module_name(name) and name not in seen:
                seen.add(name)
                result.append(name)
    return result


def build_import_source(name):
    """Return one Python-2.7-compatible REPL command; never import more than one name."""
    if not valid_module_name(name):
        raise ValueError("Unsafe module name")
    literal = json.dumps(name, ensure_ascii=True)
    # The inner program is fixed; the candidate is inserted only as a quoted
    # string literal. eval(compile(..., 'exec')) keeps the outer REPL input an
    # expression, compatible with eval-only REPL wrappers.
    inner = (
        "try:\n"
        "    _wot_module = __import__(_wot_target, globals(), locals(), ['*'])\n"
        "    _wot_status = 'imported'\n"
        "    _wot_error = ''\n"
        "except Exception as _wot_exc:\n"
        "    _wot_status = 'failed'\n"
        "    _wot_error = type(_wot_exc).__name__ + ': ' + str(_wot_exc)\n"
    )
    inner_literal = json.dumps(inner, ensure_ascii=True)
    return (
        "import sys,json; _wot_target=" + literal + "; "
        "_wot_before=set(sys.modules.keys()); "
        "_wot_program=" + inner_literal + "; "
        "eval(compile(_wot_program,'<wot-controlled-import>','exec')); "
        "_wot_after=set(sys.modules.keys()); "
        "_wot_row={'module':_wot_target,'status':_wot_status,"
        "'error':_wot_error[:2000],"
        "'newly_loaded':sorted([n for n in (_wot_after-_wot_before) if isinstance(n,(str,unicode))])[:2000],"
        "'loaded':(_wot_target in sys.modules)}; "
        "print('" + IMPORT_MARKER + "'+json.dumps(_wot_row,ensure_ascii=True))"
    )


def parse_import_result(response, requested):
    """Validate a single import result and retain only bounded primitive metadata."""
    if not valid_module_name(requested):
        raise ValueError("Unsafe requested module name")
    text = (response or "").strip()
    marker_at = text.rfind(IMPORT_MARKER)
    if not text or marker_at < 0:
        raise ValueError("REPL output does not contain " + IMPORT_MARKER)
    payload = text[marker_at + len(IMPORT_MARKER):].strip()
    try:
        row = json.loads(payload)
    except (TypeError, ValueError):
        try:
            row = ast.literal_eval(payload)
        except (SyntaxError, ValueError, TypeError) as exc:
            raise ValueError("Invalid controlled-import response: " + str(exc))
    if not isinstance(row, dict) or row.get("module") != requested:
        raise ValueError("Controlled-import response does not match requested module")
    status = row.get("status")
    if status not in ("imported", "failed"):
        raise ValueError("Unknown controlled-import status")
    loaded = row.get("newly_loaded", [])
    if not isinstance(loaded, list):
        loaded = []
    return {
        "module": requested,
        "status": status,
        "loaded": bool(row.get("loaded", False)),
        "error": str(row.get("error", ""))[:2000],
        "newly_loaded": merge_candidate_names(loaded)[:2000],
        "method": "live-repl-single-module-import",
    }
