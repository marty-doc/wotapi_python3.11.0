"""Bounded, read-only ResMgr VFS path inventory through the live WoT REPL.

Only directory listings and path-kind checks are performed. Leaf resources are
never opened, copied, parsed, decoded, or imported. Requests are serialized.
"""
from __future__ import annotations

import ast
import json
from collections import deque
from pathlib import Path

MAX_DIRECTORIES = 500
MAX_ENTRIES_PER_DIRECTORY = 500
MAX_DEPTH = 8
MAX_TOTAL_ENTRIES = 100000
EXCLUDED_ROOTS = frozenset(("mods", "res_mods"))


def _safe_path(value):
    value = str(value or "").replace("\\", "/").strip("/")
    parts = [part for part in value.split("/") if part]
    if len(value) > 2048 or any(part in (".", "..") for part in parts):
        return None
    if parts and parts[0].lower() in EXCLUDED_ROOTS:
        return None
    return "/".join(parts)


def build_directory_probe(directory):
    """Build a single-statement REPL probe for one VFS directory.

    The WoT TCP bridge compiles top-level input in single mode. Wrap the
    multi-line, read-only probe in exec(<string literal>) so it remains one
    valid interactive statement while retaining stdout capture.
    """
    path = _safe_path(directory)
    if path is None:
        raise ValueError("Unsafe or excluded VFS path")
    literal = json.dumps(path, ensure_ascii=True)
    body = (
        "import sys\n"
        "_p = %s\n"
        "_r = {'directory': _p, 'entries': [], 'error': '', "
        "'truncated': False}\n"
        "_m = sys.modules.get('ResMgr')\n"
        "if _m is None:\n"
        " _r['error'] = 'ResMgr is not already loaded'\n"
        "else:\n"
        " try:\n"
        "  _raw = _m.readDirectory(_p)\n"
        "  _items = []\n"
        "  if isinstance(_raw, (list, tuple)):\n"
        "   for _x in _raw:\n"
        "    if isinstance(_x, (list, tuple)): _items.extend(list(_x))\n"
        "    else: _items.append(_x)\n"
        "  elif _raw: _items = [_raw]\n"
        "  if not _p and not _items:\n"
        "   _root = _m.openSection('')\n"
        "   if _root is not None:\n"
        "    for _i in range(min(len(_root), %d)):\n"
        "     _items.append(_root.child(_i).name)\n"
        "  if len(_items) > %d: _r['truncated'] = True\n"
        "  for _x in _items[:%d]:\n"
        "   try: _n = unicode(_x).strip().replace(chr(92), '/')\n"
        "   except Exception: _n = str(_x).strip().replace(chr(92), '/')\n"
        "   _n = _n.strip('/')[:512]\n"
        "   if not _n or any(_q == '..' for _q in _n.split('/')): continue\n"
        "   _base = _p.rstrip('/')\n"
        "   _full = _n if (_base and (_n == _base or _n.startswith(_base + '/'))) else ((_base + '/') if _base else '') + _n\n"
        "   _parts = [x.lower() for x in _full.split('/') if x]\n"
        "   if _parts and _parts[0] in ('mods', 'res_mods'): continue\n"
        "   try: _d = bool(_m.isDir(_full))\n"
        "   except Exception: _d = _n.endswith('/')\n"
        "   try: _f = bool(_m.isFile(_full))\n"
        "   except Exception: _f = not _d\n"
        "   _leaf = _n.rsplit('/', 1)[-1]\n"
        "   _ext = ('.' + _leaf.rsplit('.', 1)[-1].lower()) if '.' in _leaf else ''\n"
        "   _r['entries'].append({'path': _full, 'name': _n, "
        "'kind': 'directory' if _d else ('file' if _f else 'unknown'), "
        "'extension': _ext})\n"
        " except Exception as _e: _r['error'] = str(_e)[:1000]\n"
        "print(repr(_r))"
    ) % (literal, MAX_ENTRIES_PER_DIRECTORY, MAX_ENTRIES_PER_DIRECTORY,
         MAX_ENTRIES_PER_DIRECTORY)
    return "exec(%s)" % json.dumps(body, ensure_ascii=True)

def parse_directory_response(response):
    """Validate one JSON response; never accept arbitrary Python expressions."""
    if not isinstance(response, str):
        raise ValueError("REPL VFS response must be text")
    try:
        value = ast.literal_eval(response)
    except (ValueError, SyntaxError, TypeError):
        value = json.loads(response)
    if not isinstance(value, dict) or not isinstance(value.get("entries", []), list):
        raise ValueError("Invalid VFS directory response")
    rows = []
    for item in value.get("entries", []):
        if not isinstance(item, dict):
            continue
        path = _safe_path(item.get("path", ""))
        kind = item.get("kind")
        if path is None or kind not in ("directory", "file", "unknown"):
            continue
        rows.append({
            "path": path,
            "name": str(item.get("name", ""))[:512],
            "kind": kind,
            "extension": str(item.get("extension", ""))[:32].lower(),
        })
    value["entries"] = rows[:MAX_ENTRIES_PER_DIRECTORY]
    value["directory"] = _safe_path(value.get("directory", "")) or ""
    value["error"] = str(value.get("error", ""))[:1000]
    value["truncated"] = bool(value.get("truncated", False))
    return value


def _load_resume_state(store):
    root = getattr(store, 'root', None)
    if root is None:
        return deque([('', 0)]), set(), None
    path = Path(root) / '_index' / 'vfs_inventory_state.json'
    if not path.is_file():
        return deque([('', 0)]), set(), path
    try:
        with path.open('r', encoding='utf-8') as stream:
            saved = json.load(stream)
        if not isinstance(saved, dict):
            raise ValueError('invalid resume state')
        pending = deque()
        for row in saved.get('pending', []):
            if isinstance(row, dict):
                value = _safe_path(row.get('path', ''))
                depth = max(0, min(int(row.get('depth', 0)), MAX_DEPTH))
                if value is not None:
                    pending.append((value, depth))
        visited = set(value for value in
                      (_safe_path(x) for x in saved.get('visited', []))
                      if value is not None)
        if pending:
            return pending, visited, path
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return deque([('', 0)]), set(), path


def _save_resume_state(path, pending, visited):
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix('.json.tmp')
    with temporary.open('w', encoding='utf-8') as stream:
        json.dump({'version': 1,
                   'pending': [{'path': p, 'depth': d} for p, d in pending],
                   'visited': sorted(visited)}, stream,
                  ensure_ascii=True, sort_keys=True)
        stream.flush()
    temporary.replace(path)

def inventory_vfs(repl, store, evidence_id_factory, check_cancel=lambda: None,
                  log=lambda _message: None, max_directories=MAX_DIRECTORIES):
    """Breadth-first path inventory with hard bounds and one REPL call at a time."""
    max_directories = max(1, min(int(max_directories), MAX_DIRECTORIES))
    pending, visited, state_path = _load_resume_state(store)
    queued = set(path for path, _depth in pending) | set(visited)
    resumed = bool(visited)
    totals = {"directories": 0, "entries_seen": 0, "files": 0, "unknown": 0,
              "errors": 0, "truncated_directories": 0,
              "depth_limited": 0, "queue_limited": 0,
              "entry_limit_reached": False}
    failures = []
    while pending and totals["directories"] < max_directories:
        check_cancel()
        directory, depth = pending.popleft()
        if directory in visited:
            continue
        visited.add(directory)
        source = "vfs-directory:" + (directory or "<root>")
        response = repl.request(build_directory_probe(directory))
        try:
            parsed = parse_directory_response(response)
        except (ValueError, TypeError) as exc:
            # Some WoT REPL bridges return their generic "OK" acknowledgement
            # when stdout is unavailable. Treat this as a bounded directory
            # failure, not as a fatal scan exception; preserve the diagnostic.
            preview = str(response or "")[:240].replace("\\r", " ").replace("\n", " ")
            parsed = {
                "directory": directory,
                "entries": [],
                "error": ("Invalid/empty REPL VFS response: %s; preview=%r" %
                          (str(exc)[:300], preview))[:1000],
                "truncated": False,
            }
            log("VFS: invalid REPL response for %s; continuing safely." %
                (directory or "<root>"))
        payload = json.dumps(parsed, ensure_ascii=True, sort_keys=True)
        store.add(evidence_id_factory("lvl5_data_resources", source, payload),
                  "lvl5_data_resources", source, payload)
        totals["directories"] += 1
        if parsed["error"]:
            totals["errors"] += 1
            failures.append({"path": directory, "error": parsed["error"]})
            log("VFS: directory unavailable: %s — %s" % (directory or "<root>", parsed["error"]))
            _save_resume_state(state_path, pending, visited)
            continue
        if parsed["truncated"]:
            totals["truncated_directories"] += 1
        stop_for_entry_limit = False
        for item in parsed["entries"]:
            if totals["entries_seen"] >= MAX_TOTAL_ENTRIES:
                totals["entry_limit_reached"] = True
                stop_for_entry_limit = True
                break
            totals["entries_seen"] += 1
            kind = item["kind"]
            if kind == "file":
                totals["files"] += 1
            elif kind == "unknown":
                totals["unknown"] += 1
            elif kind == "directory":
                child = item["path"]
                if depth >= MAX_DEPTH:
                    totals["depth_limited"] += 1
                elif child and child not in queued:
                    if len(queued) >= MAX_TOTAL_ENTRIES:
                        totals["queue_limited"] += 1
                    else:
                        queued.add(child)
                        pending.append((child, depth + 1))
        _save_resume_state(state_path, pending, visited)
        if stop_for_entry_limit:
            visited.discard(directory)
            pending.appendleft((directory, depth))
            _save_resume_state(state_path, pending, visited)
            break
        if totals["entries_seen"] >= MAX_TOTAL_ENTRIES and pending:
            totals["entry_limit_reached"] = True
            break
        if totals["directories"] % 25 == 0:
            log("VFS progress: directories=%d queued=%d files=%d errors=%d" %
                (totals["directories"], len(pending), totals["files"], totals["errors"]))
    _save_resume_state(state_path, pending, visited)
    totals["remaining_directories"] = len(pending)
    totals["resumed_from_checkpoint"] = resumed
    totals["complete"] = not pending and totals["errors"] == 0 and totals["truncated_directories"] == 0 and totals["depth_limited"] == 0 and totals["queue_limited"] == 0 and not totals["entry_limit_reached"]
    totals["failures_preview"] = failures[:50]
    log("VFS inventory batch: directories=%d entries=%d files=%d errors=%d remaining=%d resumed=%s complete=%s" %
        (totals["directories"], totals["entries_seen"], totals["files"],
         totals["errors"], totals["remaining_directories"], resumed, totals["complete"]))
    return totals
