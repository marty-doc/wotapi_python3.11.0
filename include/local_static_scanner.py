"""Read-only static inventory of the prepared WoT project res/ tree.

The local source is evidence, not runtime truth. All paths are relative to the
configured res root. ZIP and TMP files are deliberately excluded.
"""
from __future__ import annotations

import ast
import hashlib
import os
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path


SKIPPED_EXTENSIONS = {".zip", ".tmp"}
SOURCE_MARKERS = (
    ("scripts", "client"),
    ("scripts", "client_common"),
    ("scripts", "common"),
)
IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_PY2_REFACTOR = None


def _parse_python2_source(source, filename):
    global _PY2_REFACTOR
    from lib2to3.refactor import RefactoringTool, get_fixers_from_package
    if _PY2_REFACTOR is None:
        _PY2_REFACTOR = RefactoringTool(get_fixers_from_package("lib2to3.fixes"))
    converted = str(_PY2_REFACTOR.refactor_string(source + ("" if source.endswith("\\n") else "\\n"), filename))
    return ast.parse(converted, filename=filename)


def _safe_name(value):
    return isinstance(value, str) and bool(IDENTIFIER.match(value))


def _source_text(path):
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-8", "cp1251", "latin-1"):
        try:
            return raw, raw.decode(encoding), encoding
        except UnicodeDecodeError:
            continue
    return raw, raw.decode("utf-8", errors="replace"), "utf-8-replace"


def _dotted(node):
    try:
        return ast.unparse(node)
    except Exception:
        return type(node).__name__


def _function_args(node):
    args = node.args
    positional = list(getattr(args, "posonlyargs", [])) + list(args.args)
    result = {
        "positional": [item.arg for item in positional],
        "defaults": len(args.defaults),
        "keyword_only": [item.arg for item in args.kwonlyargs],
        "vararg": args.vararg.arg if args.vararg else None,
        "kwarg": args.kwarg.arg if args.kwarg else None,
    }
    return result


class _ModuleVisitor(ast.NodeVisitor):
    def __init__(self, module_name, source_path):
        self.module_name = module_name
        self.source_path = source_path
        self.scopes = []
        self.scope_kinds = []
        self.classes = []
        self.functions = []
        self.members = []
        self.constructions = []
        self.imports = []

    def _qualified(self, name):
        return ".".join([self.module_name] + self.scopes + [name])

    def visit_ClassDef(self, node):
        qualified = self._qualified(node.name)
        self.classes.append({
            "name": node.name,
            "qualified_name": qualified,
            "source_path": self.source_path,
            "line": node.lineno,
            "end_line": getattr(node, "end_lineno", None),
            "bases": [_dotted(item) for item in node.bases],
            "decorators": [_dotted(item) for item in node.decorator_list],
            "docstring": ast.get_docstring(node),
            "method_names": [
                item.name for item in node.body
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
            ],
        })
        self.scopes.append(node.name)
        self.scope_kinds.append("class")
        self.generic_visit(node)
        self.scope_kinds.pop()
        self.scopes.pop()

    def visit_FunctionDef(self, node):
        self._visit_function(node)

    def visit_AsyncFunctionDef(self, node):
        self._visit_function(node)

    def _visit_function(self, node):
        qualified = self._qualified(node.name)
        parent_is_class = bool(self.scope_kinds and self.scope_kinds[-1] == "class")
        body_statements = sum(1 for item in ast.walk(node) if isinstance(item, ast.stmt))
        nested = [
            item.name for item in ast.walk(node)
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
            and item is not node
        ]
        lambda_count = sum(1 for item in ast.walk(node) if isinstance(item, ast.Lambda))
        row = {
            "name": node.name,
            "qualified_name": qualified,
            "source_path": self.source_path,
            "line": node.lineno,
            "end_line": getattr(node, "end_lineno", None),
            "arguments": _function_args(node),
            "decorators": [_dotted(item) for item in node.decorator_list],
            "returns": _dotted(node.returns) if getattr(node, "returns", None) else None,
            "docstring": ast.get_docstring(node),
            "statement_count_including_nested": body_statements,
            "nested_functions": nested,
            "lambda_count": lambda_count,
            "async": isinstance(node, ast.AsyncFunctionDef),
        }
        self.functions.append(row)
        if parent_is_class:
            self.members.append({
                "name": node.name,
                "qualified_name": qualified,
                "owner": ".".join([self.module_name] + self.scopes),
                "member_kind": "method",
                "line": node.lineno,
                "end_line": getattr(node, "end_lineno", None),
                "decorators": row["decorators"],
                "arguments": row["arguments"],
                "docstring": row["docstring"],
            })
        self.scopes.append(node.name)
        self.scope_kinds.append("function")
        self.generic_visit(node)
        self.scope_kinds.pop()
        self.scopes.pop()

    def visit_Import(self, node):
        for item in node.names:
            self.imports.append({"module": item.name, "alias": item.asname, "line": node.lineno})

    def visit_ImportFrom(self, node):
        self.imports.append({
            "module": node.module,
            "level": node.level,
            "names": [{"name": item.name, "alias": item.asname} for item in node.names],
            "line": node.lineno,
        })

    def visit_Assign(self, node):
        self._visit_assignment(node, node.targets, node.value)

    def visit_AnnAssign(self, node):
        self._visit_assignment(node, [node.target], node.value)

    def _visit_assignment(self, node, targets, value):
        target_names = [_dotted(item) for item in targets]
        if self.scope_kinds and self.scope_kinds[-1] == "class":
            for target in target_names:
                self.members.append({
                    "name": target,
                    "qualified_name": self._qualified(target),
                    "owner": ".".join([self.module_name] + self.scopes),
                    "member_kind": "class_attribute",
                    "line": node.lineno,
                    "value_kind": type(value).__name__ if value is not None else None,
                })
        if value is not None:
            for item in ast.walk(value):
                if isinstance(item, ast.Call):
                    self.constructions.append({
                        "qualified_name": self.module_name + ".<construction>:" + str(node.lineno),
                        "source_path": self.source_path,
                        "line": node.lineno,
                        "targets": target_names,
                        "call": _dotted(item.func),
                        "runtime_instance": False,
                        "evidence_note": "Static construction site; not proof of a live instance.",
                    })


class LocalStaticScanner:
    """Cached, read-only source adapter for the project's prepared res/ tree."""

    SCANNER_NAME = "WoT Unified Scanner"
    SCANNER_VERSION = "3.0"

    def __init__(self, root, page_size=200, max_source_bytes=8_000_000):
        self.root = Path(root).resolve()
        self.page_size = max(20, min(int(page_size), 1000))
        self.max_source_bytes = int(max_source_bytes)
        self._entries = None
        self._directory_count = 0
        self._inventory_errors = []

    def available(self):
        return self.root.is_dir()

    def _inventory(self, force=False):
        if force:
            self._entries = None
        if self._entries is not None:
            return self._entries
        entries = []
        if not self.root.is_dir():
            self._entries = entries
            return entries
        directory_count = 0
        errors = []
        for current, dirs, files in os.walk(str(self.root), topdown=True, followlinks=False):
            dirs[:] = sorted(
                name for name in dirs
                if not (Path(current) / name).is_symlink()
            )
            directory_count += len(dirs)
            for filename in sorted(files):
                path = Path(current) / filename
                if path.is_symlink() or path.suffix.lower() in SKIPPED_EXTENSIONS:
                    continue
                try:
                    info = path.stat(follow_symlinks=False)
                    relative = path.relative_to(self.root).as_posix()
                    entries.append({
                        "path": relative,
                        "name": filename,
                        "extension": path.suffix.lower(),
                        "size": int(info.st_size),
                        "mtime_ns": int(info.st_mtime_ns),
                    })
                except OSError as exc:
                    errors.append({"path": str(path), "error": str(exc)})
        entries.sort(key=lambda item: item["path"].lower())
        self._entries = entries
        self._directory_count = directory_count
        self._inventory_errors = errors
        return entries

    def inventory_fingerprint(self, force=False):
        """Fingerprint eligible res/ paths and stat metadata without reading contents.

        Excluded .zip/.tmp files never participate in the fingerprint.
        """
        digest = hashlib.sha256()
        entries = self._inventory(force=force)
        for item in entries:
            row = "{}\0{}\0{}\n".format(
                item["path"], item["size"], item["mtime_ns"])
            digest.update(row.encode("utf-8", errors="surrogatepass"))
        return {
            "algorithm": "sha256-path-size-mtime-ns-v1",
            "digest": digest.hexdigest(),
            "file_count": len(self._entries or []),
            "directory_count": self._directory_count,
            "files": {
                item["path"]: [item["size"], item["mtime_ns"]]
                for item in entries
            },
        }

    def _module_name(self, relative_path):
        parts = Path(relative_path).parts
        for marker in SOURCE_MARKERS:
            for index in range(len(parts) - 1):
                if tuple(parts[index:index + 2]) == marker:
                    module_parts = list(parts[index + 2:])
                    if not module_parts:
                        return None
                    module_parts[-1] = Path(module_parts[-1]).stem
                    if module_parts[-1] == "__init__":
                        module_parts.pop()
                    if module_parts and all(_safe_name(item) for item in module_parts):
                        return ".".join(module_parts)
        return None

    def _read_python(self, entry):
        path = self.root / Path(entry["path"])
        if entry["size"] > self.max_source_bytes:
            return None, {
                "error": "source exceeds configured parse limit",
                "size": entry["size"],
            }
        raw = b""
        source = ""
        encoding = None
        try:
            raw, source, encoding = _source_text(path)
            try:
                tree = ast.parse(source, filename=entry["path"])
                parse_status = "parsed"
            except SyntaxError:
                tree = _parse_python2_source(source, entry["path"])
                parse_status = "converted_python2"
            module_name = self._module_name(entry["path"]) or (
                "resource." + Path(entry["path"]).with_suffix("").as_posix().replace("/", ".")
            )
            visitor = _ModuleVisitor(module_name, entry["path"])
            visitor.visit(tree)
            return {
                "module_name": module_name,
                "encoding": encoding,
                "sha256": hashlib.sha256(raw).hexdigest(),
                "line_count": len(source.splitlines()),
                "imports": visitor.imports,
                "classes": visitor.classes,
                "functions": visitor.functions,
                "members": visitor.members,
                "constructions": visitor.constructions,
                "parse_status": parse_status,
            }, None
        except Exception as exc:
            try:
                text = source or (self.root / Path(entry["path"])).read_text(
                    encoding="utf-8", errors="replace"
                )
            except OSError:
                text = ""
            module_name = self._module_name(entry["path"]) or (
                "resource." + Path(entry["path"]).with_suffix("").as_posix().replace("/", ".")
            )
            classes = [
                {"name": match.group(1),
                 "qualified_name": module_name + "." + match.group(1),
                 "source_path": entry["path"],
                 "line": text[:match.start()].count("\\n") + 1,
                 "end_line": None, "bases": [], "decorators": [],
                 "docstring": None, "method_names": []}
                for match in re.finditer(r"^\\s*class\\s+([A-Za-z_][A-Za-z0-9_]*)", text, re.M)
            ]
            functions = [
                {"name": match.group(1),
                 "qualified_name": module_name + "." + match.group(1),
                 "source_path": entry["path"],
                 "line": text[:match.start()].count("\\n") + 1,
                 "end_line": None, "arguments": {}, "decorators": [],
                 "returns": None, "docstring": None,
                 "statement_count_including_nested": None,
                 "nested_functions": [], "lambda_count": None, "async": False}
                for match in re.finditer(
                    r"^\\s*(?:async\\s+)?def\\s+([A-Za-z_][A-Za-z0-9_]*)", text, re.M
                )
            ]
            return {
                "module_name": module_name,
                "parse_status": "regex_fallback",
                "classes": classes,
                "functions": functions,
                "imports": [],
                "members": [],
                "constructions": [],
            }, {"error": repr(exc)}

    @staticmethod
    def _pages(items, size):
        for offset in range(0, len(items), size):
            yield offset // size, items[offset:offset + size]

    def scan_level(self, level, changed_paths=None):
        all_entries = self._inventory()
        selected = None if changed_paths is None else set(changed_paths)
        entries = (all_entries if selected is None else
                   [item for item in all_entries if item["path"] in selected])
        by_extension = Counter(item["extension"] or "[none]" for item in all_entries)
        by_root = Counter(item["path"].split("/", 1)[0] for item in all_entries)
        python_files = [item for item in entries if item["extension"] == ".py"]
        all_python_files = [item for item in all_entries if item["extension"] == ".py"]
        pyc_files = {item["path"] for item in all_entries if item["extension"] == ".pyc"}

        if level == "lvl1_architecture":
            yield {
                "record_type": "LocalResourceRoot",
                "qualified_name": "project-res-root",
                "operation": "local_resource_root",
                "status": "inspected",
                "data": {
                    "root": str(self.root),
                    "file_count": len(entries),
                    "directory_count": self._directory_count,
                    "extension_counts": dict(by_extension),
                    "top_level_resource_roots": dict(by_root),
                    "inventory_errors": self._inventory_errors[:500],
                    "skipped_extensions": sorted(SKIPPED_EXTENSIONS),
                    "read_only": True,
                },
                "source_path": ".",
            }
            for page_index, page in self._pages(entries, self.page_size):
                yield {
                    "record_type": "LocalResourceInventoryPage",
                    "qualified_name": "resource-inventory-page-%05d" % page_index,
                    "operation": "local_resource_inventory",
                    "status": "inspected",
                    "data": {"page_index": page_index, "items": page,
                             "total_files": len(entries)},
                    "source_path": ".",
                }
            return

        if level == "lvl2_components":
            yield {
                "record_type": "ResourceExtensionInventory",
                "qualified_name": "resource-extension-inventory",
                "operation": "local_resource_components",
                "status": "inspected",
                "data": {
                    "extension_counts": dict(by_extension),
                    "resource_roots": dict(by_root),
                    "python_source_files": len(python_files),
                    "compiled_python_files": len(pyc_files),
                    "xml_files": by_extension.get(".xml", 0),
                    "definition_files": by_extension.get(".def", 0),
                    "excluded_files": sorted(SKIPPED_EXTENSIONS),
                },
                "source_path": ".",
            }
            xml_entries = [item for item in entries if item["extension"] == ".xml"]
            for page_index, page in self._pages(xml_entries, self.page_size):
                rows = []
                for item in page:
                    path = self.root / Path(item["path"])
                    row = {"path": item["path"], "size": item["size"]}
                    if item["size"] <= self.max_source_bytes:
                        try:
                            root = ET.parse(str(path)).getroot()
                            row["root_tag"] = root.tag
                            row["root_attributes"] = dict(root.attrib)
                            row["direct_child_tags"] = dict(Counter(
                                child.tag for child in list(root)
                            ))
                            row["parse_status"] = "parsed"
                        except (OSError, ET.ParseError, ValueError) as exc:
                            row["parse_status"] = "failed"
                            row["error"] = repr(exc)
                    else:
                        row["parse_status"] = "size_limit"
                    rows.append(row)
                yield {
                    "record_type": "XMLResourcePage",
                    "qualified_name": "xml-resource-page-%05d" % page_index,
                    "operation": "local_xml_inventory",
                    "status": "inspected",
                    "data": {"page_index": page_index, "items": rows,
                             "total_xml": len(xml_entries)},
                    "source_path": ".",
                }
            def_entries = [item for item in entries if item["extension"] == ".def"]
            for page_index, page in self._pages(def_entries, self.page_size):
                rows = []
                for item in page:
                    row = {"path": item["path"], "size": item["size"]}
                    if item["size"] <= self.max_source_bytes:
                        try:
                            _, text, encoding = _source_text(self.root / Path(item["path"]))
                            lines = [line.strip() for line in text.splitlines() if line.strip()]
                            row.update({
                                "encoding": encoding,
                                "line_count": len(text.splitlines()),
                                "nonempty_preview": lines[:40],
                                "parse_status": "text_inventory",
                            })
                        except OSError as exc:
                            row.update({"parse_status": "failed", "error": repr(exc)})
                    else:
                        row["parse_status"] = "size_limit"
                    rows.append(row)
                yield {
                    "record_type": "DefinitionResourcePage",
                    "qualified_name": "definition-resource-page-%05d" % page_index,
                    "operation": "local_definition_inventory",
                    "status": "inspected",
                    "data": {"page_index": page_index, "items": rows,
                             "total_definitions": len(def_entries)},
                    "source_path": ".",
                }
            return

        if level == "lvl3_packages":
            packages = {}
            for item in python_files:
                if Path(item["path"]).name != "__init__.py":
                    continue
                module_name = self._module_name(item["path"])
                if not module_name:
                    continue
                packages[module_name] = item
            for name, item in sorted(packages.items()):
                yield {
                    "record_type": "Package",
                    "qualified_name": name,
                    "operation": "local_package_inventory",
                    "status": "discovered",
                    "data": {
                        "module_name": name,
                        "init_path": item["path"],
                        "size": item["size"],
                        "source": "prepared_python_source",
                    },
                    "source_path": item["path"],
                }
            return

        if level == "lvl4_modules":
            source_by_stem = {
                str(Path(item["path"]).with_suffix("")).lower(): item
                for item in all_python_files
            }
            for item in python_files:
                module_name = self._module_name(item["path"])
                if not module_name:
                    continue
                companion = str(Path(item["path"]).with_suffix(".pyc"))
                parsed, parse_error = self._read_python(item)
                yield {
                    "record_type": "Module",
                    "qualified_name": module_name,
                    "operation": "local_module_inventory",
                    "status": "inspected" if parsed and parsed.get("parse_status") in (
                        "parsed", "converted_python2") else "partial",
                    "data": {
                        "module_name": module_name,
                        "source_path": item["path"],
                        "source_size": item["size"],
                        "compiled_companion": companion if companion in pyc_files else None,
                        "is_package": Path(item["path"]).name == "__init__.py",
                        "origin": "res",
                        "source_sha256": parsed.get("sha256") if parsed else None,
                        "parse_status": parsed.get("parse_status") if parsed else "failed",
                        "parse_error": parse_error,
                        "imports": parsed.get("imports", []) if parsed else [],
                        "class_count": len(parsed.get("classes", [])) if parsed else 0,
                        "function_count": len(parsed.get("functions", [])) if parsed else 0,
                    },
                    "source_path": item["path"],
                }
            compiled_only = [
                item for item in entries
                if item["extension"] == ".pyc"
                and str(Path(item["path"]).with_suffix("")).lower() not in source_by_stem
            ]
            for item in compiled_only:
                yield {
                    "record_type": "CompiledOnlyModule",
                    "qualified_name": "compiled:" + item["path"],
                    "operation": "local_compiled_module_inventory",
                    "status": "discovered",
                    "data": {"path": item["path"], "size": item["size"],
                             "magic_hex": (self.root / item["path"]).read_bytes()[:4].hex()},
                    "source_path": item["path"],
                }
            for item in entries:
                if item["extension"] != ".pyc":
                    continue
                source_path = Path(item["path"]).with_suffix(".py").as_posix()
                source_key = str(Path(item["path"]).with_suffix("")).lower()
                yield {
                    "record_type": "CompiledModuleArtifact",
                    "qualified_name": "compiled-artifact:" + item["path"],
                    "operation": "local_compiled_artifact_inventory",
                    "status": "discovered",
                    "data": {
                        "path": item["path"],
                        "size": item["size"],
                        "magic_hex": (self.root / item["path"]).read_bytes()[:4].hex(),
                        "source_path": source_path if source_key in source_by_stem else None,
                        "has_source_companion": source_key in source_by_stem,
                    },
                    "source_path": item["path"],
                }
            return

        if level in ("lvl5_types", "lvl6_members", "lvl7_objects", "lvl8_implementation"):
            for index, item in enumerate(python_files):
                parsed, error = self._read_python(item)
                if parsed is None:
                    continue
                if level == "lvl5_types":
                    for row in parsed["classes"]:
                        yield {
                            "record_type": "Class",
                            "qualified_name": row["qualified_name"],
                            "operation": "local_class_ast",
                            "status": "inspected" if parsed["parse_status"] in ("parsed", "converted_python2") else "partial",
                            "data": {**row, "module": parsed["module_name"],
                                     "parse_status": parsed["parse_status"],
                                     "parse_error": error},
                            "source_path": item["path"],
                        }
                elif level == "lvl6_members":
                    for row in parsed["members"]:
                        yield {
                            "record_type": "ClassMember",
                            "qualified_name": row["qualified_name"],
                            "operation": "local_class_member_ast",
                            "status": "inspected" if parsed["parse_status"] == "parsed" else "partial",
                            "data": {**row, "module": parsed["module_name"],
                                     "parse_status": parsed["parse_status"]},
                            "source_path": item["path"],
                        }
                elif level == "lvl7_objects":
                    for row_index, row in enumerate(parsed["constructions"]):
                        yield {
                            "record_type": "ObjectConstructionSite",
                            "qualified_name": row["qualified_name"] + ":%04d" % row_index,
                            "operation": "local_object_construction_site",
                            "status": "discovered",
                            "data": {**row, "module": parsed["module_name"],
                                     "source_path": item["path"]},
                            "source_path": item["path"],
                        }
                else:
                    for row in parsed["functions"]:
                        yield {
                            "record_type": "Function",
                            "qualified_name": row["qualified_name"],
                            "operation": "local_function_implementation",
                            "status": "inspected" if parsed["parse_status"] == "parsed" else "partial",
                            "data": {**row, "module": parsed["module_name"],
                                     "source_sha256": parsed.get("sha256"),
                                     "parse_status": parsed["parse_status"],
                                     "parse_error": error,
                                     "source_size": item["size"]},
                            "source_path": item["path"],
                        }
            return

        raise ValueError("Unknown research level: %s" % level)
