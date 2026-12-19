"""Resolve Python 2.7 co_filename metadata against local decompiled sources.

This module reads source files only. It never imports, compiles or executes them.
"""
from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path


MAX_SOURCE_BYTES = 4 * 1024 * 1024
MAX_INDEX_FILES = 50000
MAX_EXTRACT_CHARS = 16000


def _normalise(value):
    value = str(value or "").replace("\\", "/").strip()
    value = re.sub(r"/+", "/", value)
    while value.startswith("./"):
        value = value[2:]
    return value.lstrip("/")


def _safe_relative(value):
    value = _normalise(value)
    parts = [part for part in value.split("/") if part]
    if not parts or any(part in (".", "..") for part in parts):
        return None
    return "/".join(parts)


def _extract_definition(source, symbol, line_hint=None):
    if not symbol or not re.match(r"^[A-Za-z_]\w*$", str(symbol)):
        return None
    lines = source.splitlines()
    pattern = re.compile(r"^([ \t]*)(?:async\s+)?def\s+" +
                         re.escape(str(symbol)) + r"\s*\(")
    matches = [index for index, line in enumerate(lines) if pattern.match(line)]
    if not matches:
        return None
    if line_hint:
        try:
            start = min(matches, key=lambda index: abs((index + 1) - int(line_hint)))
        except (TypeError, ValueError):
            start = matches[0]
    else:
        start = matches[0]
    indent = len(lines[start]) - len(lines[start].lstrip(" \t"))
    block_start = start
    while block_start > 0:
        previous = lines[block_start - 1]
        stripped = previous.lstrip()
        if stripped.startswith("@") and (len(previous) - len(stripped)) == indent:
            block_start -= 1
            continue
        break
    end = len(lines)
    for index in range(start + 1, len(lines)):
        line = lines[index]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        current_indent = len(line) - len(line.lstrip(" \t"))
        if current_indent <= indent:
            end = index
            break
    snippet = "\n".join(lines[block_start:end]).rstrip()
    return snippet[:MAX_EXTRACT_CHARS] if snippet else None


class SourceReferenceResolver:
    """Find recorded runtime source paths inside one or more local reference roots."""

    def __init__(self, roots, max_file_bytes=MAX_SOURCE_BYTES,
                 max_index_files=MAX_INDEX_FILES):
        if isinstance(roots, (str, Path)):
            roots = [roots]
        self.roots = [Path(root).expanduser() for root in (roots or [])]
        self.max_file_bytes = max(1, int(max_file_bytes))
        self.max_index_files = max(1, int(max_index_files))
        self._index = None

    def _candidate_paths(self, filename):
        relative = _safe_relative(filename)
        if not relative:
            return []
        candidates = []
        variants = [relative]
        parts = relative.split("/")
        if "scripts" in parts:
            variants.append("/".join(parts[parts.index("scripts"):]))
        for root in self.roots:
            for variant in dict.fromkeys(variants):
                path = root / Path(*variant.split("/"))
                try:
                    if path.is_file() and path.stat().st_size <= self.max_file_bytes:
                        resolved = path.resolve()
                        if any(resolved == r.resolve() or r.resolve() in resolved.parents
                               for r in self.roots if r.exists()):
                            candidates.append(resolved)
                except OSError:
                    continue
        return list(dict.fromkeys(candidates))

    def _build_index(self):
        index = {}
        visited = 0
        for root in self.roots:
            if not root.is_dir():
                continue
            for current, dirs, files in os.walk(str(root), followlinks=False):
                dirs[:] = sorted(d for d in dirs if d not in (".git", "__pycache__"))
                for name in sorted(files):
                    if not name.lower().endswith(".py"):
                        continue
                    visited += 1
                    if visited > self.max_index_files:
                        self._index = index
                        return
                    path = Path(current) / name
                    try:
                        if path.stat().st_size > self.max_file_bytes:
                            continue
                        resolved = path.resolve()
                        index.setdefault(name.lower(), []).append(resolved)
                        rel = resolved.relative_to(root.resolve()).as_posix().lower()
                        index.setdefault(rel, []).append(resolved)
                    except (OSError, ValueError):
                        continue
        self._index = index

    def resolve(self, filename, symbol=None, line_hint=None):
        relative = _safe_relative(filename)
        if not relative:
            return {"status": "invalid_path", "runtime_filename": str(filename or "")}
        candidates = self._candidate_paths(relative)
        match_kind = "exact"
        if not candidates:
            if self._index is None:
                self._build_index()
            keys = [relative.lower()]
            parts = relative.split("/")
            if "scripts" in parts:
                keys.append("/".join(parts[parts.index("scripts"):]).lower())
            for key in keys:
                candidates.extend(self._index.get(key, []))
            candidates = list(dict.fromkeys(candidates))
            if not candidates:
                for key in keys:
                    candidates.extend(self._index.get(Path(key).name.lower(), []))
                candidates = list(dict.fromkeys(candidates))
            match_kind = "indexed_path"
        if len(candidates) != 1:
            return {
                "status": "not_found" if not candidates else "ambiguous",
                "runtime_filename": relative,
                "candidate_count": len(candidates),
                "candidates": [str(path) for path in candidates[:8]],
            }
        path = candidates[0]
        try:
            raw = path.read_bytes()
        except OSError as exc:
            return {"status": "read_error", "runtime_filename": relative,
                    "path": str(path), "error": str(exc)[:300]}
        if len(raw) > self.max_file_bytes:
            return {"status": "too_large", "runtime_filename": relative,
                    "path": str(path), "size_bytes": len(raw)}
        source = raw.decode("utf-8-sig", "replace")
        snippet = _extract_definition(source, symbol, line_hint)
        return {
            "status": "matched",
            "match_kind": match_kind,
            "runtime_filename": relative,
            "path": str(path),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "size_bytes": len(raw),
            "symbol": symbol,
            "line_hint": line_hint,
            "definition_found": snippet is not None,
            "definition_source": snippet,
        }
