"""Build a unified, read-only catalog from the extracted reference tree and ZIP fallback.

Python sources are parsed as text only: never imported, compiled or executed.
The extracted tree is authoritative when it contains the same module as the ZIP.
"""
from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import json
import os
import tempfile
import zipfile
from pathlib import Path

try:
    import build_client_reference as base
except ModuleNotFoundError:
    from tools import build_client_reference as base


def _module_record(path, raw):
    source = raw.decode("utf-8-sig", "replace")
    name = base._module_name(path)
    if not name:
        return None
    package = path.replace("\\", "/").endswith("/__init__.py")
    symbols = base._symbols(source)
    attrs = base._class_attributes(source, symbols)
    imports = base._imports(source, name, package)
    normalized_path = path.replace("\\", "/")
    if normalized_path.startswith("scripts/"):
        normalized_path = normalized_path[len("scripts/"):]
    return {
        "path": normalized_path,
        "reference_path": path.replace("\\", "/"),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest()[:20],
        "imports": imports,
        "symbols": symbols,
        "constants": base._module_constants(source),
        "class_attributes": attrs,
        "api_metadata": base._source_api_metadata(source, symbols),
        "contract_metadata": base._static_contract_metadata(
            source, symbols, attrs, base._module_constants(source)),
        "symbol_count": len(symbols),
        "class_count": sum(1 for item in symbols if item.get("kind") == "class"),
        "function_count": sum(1 for item in symbols if item.get("kind") == "def"),
        "doc": base._extract_docstring(source.splitlines(), 0),
        "source_origin": "reference_directory",
    }


def build(zip_path, output, roots):
    zip_path = Path(zip_path)
    output = Path(output)
    roots = [Path(value).expanduser() for value in roots]
    output.parent.mkdir(parents=True, exist_ok=True)
    intermediate = output.with_name(output.name + ".base.tmp")
    try:
        payload = base.build(zip_path, intermediate, roots)
        with gzip.open(intermediate, "rt", encoding="utf-8") as stream:
            payload = json.load(stream)

        modules = payload.get("modules", {})
        # Keep one inventory row per relative path when ZIP and extracted tree overlap.
        root_names = {root.name for root in roots}
        directory_paths = {
            item.get("path") for item in payload.get("resources", [])
            if item.get("container") in root_names
        }
        payload["resources"] = [
            item for item in payload.get("resources", [])
            if item.get("container") in root_names
            or item.get("path") not in directory_paths
        ]
        directory_seen = 0
        directory_python = 0
        directory_indexed = 0
        directory_skipped = 0
        total_source_bytes = 0
        # Directory files take precedence over ZIP entries, root order is stable.
        for root in roots:
            if not root.is_dir():
                continue
            for current, dirs, files in os.walk(str(root), followlinks=False):
                dirs[:] = sorted(
                    name for name in dirs
                    if name not in (".git", "__pycache__", ".svn")
                    and not (Path(current) / name).is_symlink()
                )
                for filename in sorted(files):
                    path = Path(current) / filename
                    if path.is_symlink():
                        continue
                    directory_seen += 1
                    if directory_seen > base.MAX_ARCHIVE_ENTRIES:
                        directory_skipped += 1
                        continue
                    if path.suffix.lower() != ".py":
                        continue
                    directory_python += 1
                    try:
                        stat = path.stat()
                        relative = path.relative_to(root).as_posix()
                        if stat.st_size > base.MAX_SOURCE_BYTES:
                            directory_skipped += 1
                            continue
                        if total_source_bytes + stat.st_size > base.MAX_TOTAL_SOURCE_BYTES:
                            directory_skipped += 1
                            continue
                        name = base._module_name(relative)
                        if not name:
                            continue
                        raw = path.read_bytes()
                    except OSError:
                        directory_skipped += 1
                        continue
                    total_source_bytes += len(raw)
                    record = _module_record(relative, raw)
                    if record is None:
                        continue
                    modules[name] = record
                    directory_indexed += 1

        reverse = collections.defaultdict(set)
        roots_count = collections.Counter()
        for name, item in modules.items():
            rel = item.get("path", "")
            first = rel.split("/", 1)[0] if rel else "other"
            roots_count[first] += 1
            for dependency in item.get("imports", []):
                reverse[dependency].add(name)
        for name, item in modules.items():
            item["imported_by_count"] = len(reverse.get(name, ()))
            item["imported_by_sample"] = sorted(reverse.get(name, ()))[:12]

        payload["schema_version"] = 8
        payload["modules"] = dict(sorted(modules.items()))
        payload["source_file_count"] = len(modules)
        payload["roots"] = dict(sorted(roots_count.items()))
        payload["archive_module_count"] = sum(
            1 for item in modules.values()
            if item.get("source_origin") != "reference_directory")
        payload["directory_module_count"] = directory_indexed
        payload["directory_python_files_seen"] = directory_python
        payload["directory_files_seen"] = directory_seen
        payload["directory_python_files_skipped"] = directory_skipped
        payload["module_precedence"] = "reference_directory_over_zip"

        temporary = output.with_name(output.name + ".tmp")
        try:
            with open(temporary, "wb") as target:
                with gzip.GzipFile(fileobj=target, mode="wb",
                                   compresslevel=6, mtime=0) as stream:
                    stream.write(json.dumps(
                        payload, ensure_ascii=True, sort_keys=True,
                        separators=(",", ":")).encode("utf-8"))
                target.flush()
                os.fsync(target.fileno())
            os.replace(str(temporary), str(output))
        finally:
            try:
                if temporary.exists():
                    temporary.unlink()
            except OSError:
                pass
        return payload
    finally:
        try:
            if intermediate.exists():
                intermediate.unlink()
        except OSError:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zip", help="supplementary source archive")
    parser.add_argument("output", help="generated gzip catalog")
    parser.add_argument("--root", action="append", default=[],
                        help="reference directory to index; repeatable")
    args = parser.parse_args()
    try:
        result = build(args.zip, args.output, args.root)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.exit(2, "Cannot build reference catalog: %s\\n" % exc)
    print("Reference catalog: %d modules (%d extracted-tree, %d ZIP-only); %d resources." % (
        result["source_file_count"], result.get("directory_module_count", 0),
        result.get("archive_module_count", 0), result.get("resource_count", 0)))
    print("Directory Python files: %d seen, %d skipped." % (
        result.get("directory_python_files_seen", 0),
        result.get("directory_python_files_skipped", 0)))
    print("Roots: %s" % json.dumps(result.get("roots", {}), sort_keys=True))
