"""Build a bounded, non-executable index from the local decompiled WoT scripts ZIP.

Usage: python tools/build_client_reference.py reference/scripts.zip data/client_reference.json.gz

The ZIP is read in place. Source is never extracted, imported or executed.
"""
from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import json
import os
import re
import io
import ast
import tokenize
import zipfile
from pathlib import Path

IMPORT_RE = re.compile(r"^\s*(?:from\s+([.\w]+)\s+import\s+([^\n]+)|import\s+([^\n]+))", re.M)
SYMBOL_RE = re.compile(r"^([ \t]*)(async\s+)?(def|class)\s+([A-Za-z_]\w*)\s*(\([^\n]*\))?", re.M)
MAX_SOURCE_BYTES = 4 * 1024 * 1024
MAX_IMPORTS = None
MAX_SYMBOLS = None
MAX_ARCHIVE_ENTRIES = 50000
MAX_TOTAL_SOURCE_BYTES = 512 * 1024 * 1024
MAX_COMPRESSION_RATIO = 1000
MAX_RESOURCE_BYTES = 4 * 1024 * 1024
MAX_RESOURCE_TOTAL_BYTES = 512 * 1024 * 1024
MAX_TEXT_PREVIEW_BYTES = 64 * 1024
MAX_TEXT_PREVIEW_CHARS = 4000
TEXT_EXTENSIONS = {".xml", ".json", ".jsonl", ".ini", ".cfg", ".conf",
                   ".yaml", ".yml", ".csv", ".txt", ".def", ".py",
                   ".html", ".css", ".js", ".as", ".gui", ".visual"}


def _safe_member_name(value):
    name = value.replace("\\", "/")
    if name.startswith("/") or re.match(r"^[A-Za-z]:", name):
        return None
    parts = name.split("/")
    if any(part in ("", ".", "..") for part in parts[:-1]):
        return None
    return name


def _module_name(path):
    """Resolve common archive layouts without requiring extraction."""
    safe = _safe_member_name(path)
    if not safe or not safe.endswith(".py"):
        return None
    parts = safe.split("/")
    if "__pycache__" in parts:
        return None

    prefixes = (
        ("scripts", "client"), ("scripts", "common"),
        ("scripts", "client_common"), ("client",),
        ("common",), ("client_common",),
    )
    root = None
    for prefix in prefixes:
        if tuple(parts[:len(prefix)]) == prefix:
            root = prefix[-1]
            parts = parts[len(prefix):]
            break
    if root is None or not parts:
        return None
    parts[-1] = parts[-1][:-3]
    if parts[-1] == "__init__":
        parts.pop()
    if not parts:
        return None
    if any(not re.match(r"^[A-Za-z_]\w*$", part) for part in parts):
        return None
    return ".".join(parts)


def _imports(source, module_name=None, is_package=False):
    result = set()

    def resolve_from_name(from_name):
        leading = len(from_name) - len(from_name.lstrip("."))
        suffix = from_name[leading:]
        if leading:
            package = module_name if is_package else (module_name or "").rpartition(".")[0]
            parts = [part for part in package.split(".") if part]
            keep = max(0, len(parts) - (leading - 1))
            base = parts[:keep] + ([part for part in suffix.split(".") if part] if suffix else [])
            return ".".join(base)
        return from_name

    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
        ignored = (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,
                   tokenize.DEDENT, tokenize.COMMENT, tokenize.ENDMARKER)
        skip_import = set()
        for index, item in enumerate(tokens):
            if item.type != tokenize.NAME or item.string not in ("from", "import"):
                continue
            if index in skip_import:
                continue
            if item.string == "from":
                depth = 0
                import_index = None
                for cursor in range(index + 1, len(tokens)):
                    current = tokens[cursor]
                    if current.type == tokenize.OP:
                        if current.string in ("(", "[", "{"):
                            depth += 1
                        elif current.string in (")", "]", "}"):
                            depth = max(0, depth - 1)
                    if depth == 0 and current.type == tokenize.NAME and current.string == "import":
                        import_index = cursor
                        break
                    if depth == 0 and current.type == tokenize.NEWLINE:
                        break
                if import_index is None:
                    continue
                from_name = "".join(
                    part.string for part in tokens[index + 1:import_index]
                    if part.type not in ignored
                )
                resolved = resolve_from_name(from_name)
                if resolved:
                    result.add(resolved)
                names = tokens[import_index + 1:]
                skip_import.add(import_index)
            else:
                resolved = None
                names = tokens[index + 1:]

            depth = 0
            end_index = len(names)
            for cursor, current in enumerate(names):
                if current.type == tokenize.OP:
                    if current.string in ("(", "[", "{"):
                        depth += 1
                    elif current.string in (")", "]", "}"):
                        depth = max(0, depth - 1)
                if current.type == tokenize.NEWLINE and depth == 0:
                    end_index = cursor
                    break
            names = [part for part in names[:end_index] if part.type not in ignored]
            if len(names) >= 2 and names[0].type == tokenize.OP and names[0].string == "(" \
                    and names[-1].type == tokenize.OP and names[-1].string == ")":
                names = names[1:-1]
            for group in _split_token_groups(names):
                group = [part for part in group
                         if not (part.type == tokenize.OP and part.string in ("(", ")"))]
                if not group or (group[0].type == tokenize.OP and group[0].string == "*"):
                    continue
                alias_index = next((n for n, part in enumerate(group)
                                    if part.type == tokenize.NAME and part.string == "as"), len(group))
                imported = "".join(part.string for part in group[:alias_index])
                if not imported:
                    continue
                if resolved is not None:
                    if re.match(r"^[A-Za-z_]\w*$", imported):
                        result.add(resolved + "." + imported)
                elif re.match(r"^[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*$", imported):
                    result.add(imported)
        return sorted(result)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        # Keep a best-effort path for malformed source; this is static metadata only.
        for match in IMPORT_RE.finditer(source):
            from_name, from_items, direct_items = match.groups()
            if from_name:
                resolved = resolve_from_name(from_name)
                if resolved:
                    result.add(resolved)
                for item in (from_items or "").split(","):
                    item = item.strip().strip("() ").split(" as ", 1)[0].strip()
                    if item and re.match(r"^[A-Za-z_]\w*$", item) and resolved:
                        result.add(resolved + "." + item)
            else:
                for item in (direct_items or "").split(","):
                    item = item.strip().split(" as ", 1)[0].strip()
                    if item and re.match(r"^[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*$", item):
                        result.add(item)
        return sorted(result)


def _extract_docstring(lines, start_index):
    index = start_index
    while index < len(lines) and (not lines[index].strip() or lines[index].lstrip().startswith("#")):
        index += 1
    if index >= len(lines):
        return ""
    line = lines[index].strip()
    for quote in ('"""', "'''", '"', "'"):
        if line.startswith(quote):
            body = line[len(quote):]
            if len(quote) == 3:
                if quote in body:
                    body = body.split(quote, 1)[0]
                else:
                    chunks = [body]
                    index += 1
                    while index < len(lines) and len("\n".join(chunks)) < 1000:
                        current = lines[index]
                        if quote in current:
                            chunks.append(current.split(quote, 1)[0])
                            break
                        chunks.append(current)
                        index += 1
                    body = "\n".join(chunks)
            else:
                body = body.rsplit(quote, 1)[0] if quote in body else body
            return " ".join(body.strip().split())[:500]
    return ""


def _token_text(source, token_info):
    lines = source.splitlines(True)
    (start_line, start_col), (end_line, end_col) = token_info
    if start_line == end_line:
        return lines[start_line - 1][start_col:end_col]
    return (lines[start_line - 1][start_col:] +
            "".join(lines[start_line:end_line - 1]) +
            lines[end_line - 1][:end_col])


def _split_token_groups(tokens):
    groups, current = [], []
    depth = 0
    for item in tokens:
        if item.type == tokenize.OP:
            if item.string in ("(", "[", "{"):
                depth += 1
            elif item.string in (")", "]", "}"):
                depth = max(0, depth - 1)
            elif item.string == "," and depth == 0:
                if current:
                    groups.append(current)
                current = []
                continue
        current.append(item)
    if current:
        groups.append(current)
    return groups


def _parameter_metadata(source, tokens):
    result = []
    for group in _split_token_groups(tokens):
        group = [item for item in group if item.type not in (
            tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,
            tokenize.DEDENT, tokenize.COMMENT,
        )]
        if not group:
            continue
        raw = _token_text(source, (group[0].start, group[-1].end)).strip()
        if not raw or raw == "/":
            continue
        depth = 0
        equal_at = colon_at = None
        for index, item in enumerate(group):
            if item.type == tokenize.OP:
                if item.string in ("(", "[", "{"):
                    depth += 1
                elif item.string in (")", "]", "}"):
                    depth = max(0, depth - 1)
                elif depth == 0 and item.string == "=" and equal_at is None:
                    equal_at = index
                elif depth == 0 and item.string == ":" and colon_at is None:
                    colon_at = index
        star_count = 2 if group[0].type == tokenize.OP and group[0].string == "**" else 0
        if star_count == 0:
            for part in group:
                if part.type == tokenize.OP and part.string == "*":
                    star_count += 1
                else:
                    break
        kind = "var_keyword" if star_count >= 2 else (
            "var_positional" if star_count == 1 else "positional_or_keyword"
        )
        name_token = next((item for item in group
                           if item.type == tokenize.NAME and item.string not in ("None",)), None)
        name = name_token.string if name_token else raw
        if equal_at is not None:
            default = _token_text(source, (group[equal_at + 1].start, group[-1].end)).strip()
        else:
            default = None
        if colon_at is not None:
            stop = equal_at if equal_at is not None else len(group)
            annotation = _token_text(source, (group[colon_at + 1].start,
                                               group[stop - 1].end)).strip() if colon_at + 1 < stop else ""
        else:
            annotation = None
        result.append({
            "name": name, "kind": kind, "default": default,
            "annotation": annotation, "raw": raw,
        })
    return result


def _symbols(source):
    """Extract complete declaration headers from Python 2/3 source without executing it."""
    lines = source.splitlines()
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        tokens = []
    result = []
    class_stack = []
    ignored = (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,
               tokenize.DEDENT, tokenize.COMMENT, tokenize.ENDMARKER)
    for index, item in enumerate(tokens):
        if item.type != tokenize.NAME or item.string not in ("def", "class"):
            continue
        name_index = index + 1
        while name_index < len(tokens) and tokens[name_index].type in ignored:
            name_index += 1
        if name_index >= len(tokens) or tokens[name_index].type != tokenize.NAME:
            continue
        name = tokens[name_index].string
        header_end = None
        paren = bracket = brace = 0
        open_index = close_index = None
        for cursor in range(name_index + 1, len(tokens)):
            current = tokens[cursor]
            if current.type == tokenize.OP:
                value = current.string
                if value == "(":
                    if paren == 0 and bracket == 0 and brace == 0 and open_index is None:
                        open_index = cursor
                    paren += 1
                elif value == ")":
                    paren = max(0, paren - 1)
                    if paren == 0 and open_index is not None and close_index is None:
                        close_index = cursor
                elif value == "[":
                    bracket += 1
                elif value == "]":
                    bracket = max(0, bracket - 1)
                elif value == "{":
                    brace += 1
                elif value == "}":
                    brace = max(0, brace - 1)
                elif value == ":" and paren == 0 and bracket == 0 and brace == 0:
                    header_end = cursor
                    break
        if header_end is None:
            continue
        indent = len(lines[item.start[0] - 1]) - len(lines[item.start[0] - 1].lstrip(" \t"))
        while class_stack and class_stack[-1][0] >= indent:
            class_stack.pop()
        end_token = tokens[header_end]
        header = _token_text(source, (item.start, end_token.end)).strip()
        symbol = {
            "kind": item.string,
            "name": name,
            "line": item.start[0],
            "end_line": end_token.end[0],
            "signature": header,
        }
        parent = class_stack[-1][1] if class_stack and indent > class_stack[-1][0] else None
        if parent:
            symbol["owner"] = parent
            symbol["qualname"] = parent + "." + name
        else:
            symbol["qualname"] = name
        decorator_lines = []
        cursor_line = item.start[0] - 2
        while cursor_line >= 0:
            candidate = lines[cursor_line]
            stripped = candidate.lstrip(" \t")
            candidate_indent = len(candidate) - len(stripped)
            if candidate_indent == indent and stripped.startswith("@"):
                decorator_lines.insert(0, stripped.rstrip())
                cursor_line -= 1
                continue
            break
        if decorator_lines:
            symbol["decorators"] = decorator_lines
            symbol["is_property"] = any(
                value == "@property" or value.endswith(".setter") or value.endswith(".getter")
                for value in decorator_lines
            )
        if item.string == "class":
            if open_index is not None and close_index is not None and close_index < header_end:
                symbol["bases"] = [
                    _token_text(source, (group[0].start, group[-1].end)).strip()
                    for group in _split_token_groups(tokens[open_index + 1:close_index])
                ]
            else:
                symbol["bases"] = []
            class_stack.append((indent, symbol["qualname"]))
        elif open_index is not None and close_index is not None and close_index < header_end:
            params = tokens[open_index + 1:close_index]
            symbol["args"] = _token_text(source, (params[0].start, params[-1].end)).strip() if params else ""
            symbol["parameters"] = _parameter_metadata(source, params)
            symbol["argument_names"] = [entry["name"] for entry in symbol["parameters"]]
            trailing = tokens[close_index + 1:header_end]
            if trailing:
                return_text = _token_text(source, (trailing[0].start, trailing[-1].end)).strip()
                if return_text.startswith("->"):
                    symbol["return_annotation"] = return_text[2:].strip()
        doc = _extract_docstring(lines, end_token.end[0])
        if doc:
            symbol["doc"] = doc
        result.append(symbol)
    # Keep a conservative fallback for damaged/tokenization-hostile files.
    if not result:
        class_stack = []
        for match in SYMBOL_RE.finditer(source):
            indent, _async, kind, name, signature = match.groups()
            depth = len(indent.expandtabs(4))
            if depth > 4:
                continue
            while class_stack and class_stack[-1][0] >= depth:
                class_stack.pop()
            line_no = source.count("\n", 0, match.start()) + 1
            item = {"kind": kind, "name": name, "line": line_no}
            if kind == "class":
                item["qualname"] = name
                item["bases"] = [x.strip() for x in (signature or "")[1:-1].split(",") if x.strip()]
                class_stack.append((depth, name))
            elif class_stack:
                item["owner"] = class_stack[-1][1]
                item["qualname"] = class_stack[-1][1] + "." + name
            if signature:
                item["args"] = signature[1:-1]
            doc = _extract_docstring(lines, line_no)
            if doc:
                item["doc"] = doc
            result.append(item)
    return result


def _module_constants(source):
    """Capture uppercase constants and their literal/type hints without evaluation."""
    result = []
    pattern = re.compile(r"^([ \t]*)([A-Z][A-Z0-9_]*)[ \t]*=[ \t]*(.+)$", re.M)
    for match in pattern.finditer(source):
        expression = match.group(3).strip()
        if not expression or len(expression) > 1000:
            continue
        row = {"name": match.group(2), "line": source.count("\n", 0, match.start()) + 1,
               "expression": expression}
        try:
            value = ast.literal_eval(expression)
            row["literal_type"] = type(value).__name__
            if isinstance(value, (str, int, float, bool, type(None))):
                row["literal_value"] = value
            elif isinstance(value, (tuple, list)) and len(value) <= 64:
                row["literal_value"] = value
        except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
            row["literal_type"] = "expression"
        result.append(row)
    return result


def _class_attributes(source, symbols):
    """Extract direct class-body assignments without importing or evaluating source."""
    lines = source.splitlines()
    result = []
    class_symbols = [item for item in symbols if item.get("kind") == "class"]
    for class_item in class_symbols:
        line_index = int(class_item.get("line", 1)) - 1
        if line_index < 0 or line_index >= len(lines):
            continue
        class_line = lines[line_index]
        class_indent = len(class_line) - len(class_line.lstrip(" \t"))
        body_indent = class_indent + 4
        cursor = line_index + 1
        while cursor < len(lines):
            line = lines[cursor]
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                cursor += 1
                continue
            indent = len(line) - len(line.lstrip(" \t"))
            if indent <= class_indent:
                break
            if indent != body_indent:
                cursor += 1
                continue
            match = re.match(r"^[ \t]*([A-Za-z_]\w*)[ \t]*=[ \t]*(.*)$", line)
            if not match:
                cursor += 1
                continue
            name, expression = match.groups()
            if name.startswith("__") and name.endswith("__") and name not in ("__slots__", "__annotations__", "__metaclass__"):
                cursor += 1
                continue
            start_line = cursor
            parts = [expression]
            cursor += 1
            # Tokenize the accumulated expression to find unfinished delimiters.
            while cursor < len(lines):
                try:
                    expr_tokens = tokenize.generate_tokens(io.StringIO("\n".join(parts) + "\n").readline)
                    depth = 0
                    for token in expr_tokens:
                        if token.type == tokenize.OP:
                            if token.string in ("(", "[", "{"):
                                depth += 1
                            elif token.string in (")", "]", "}"):
                                depth = max(0, depth - 1)
                    if depth <= 0 and not parts[-1].rstrip().endswith("\\"):
                        break
                except (tokenize.TokenError, IndentationError, SyntaxError):
                    pass
                next_line = lines[cursor]
                next_stripped = next_line.strip()
                if not next_stripped:
                    cursor += 1
                    continue
                next_indent = len(next_line) - len(next_line.lstrip(" \t"))
                if next_indent <= class_indent:
                    break
                parts.append(next_stripped)
                cursor += 1
            expression = "\n".join(parts).strip()
            row = {
                "owner": class_item.get("qualname", class_item.get("name")),
                "name": name,
                "line": start_line + 1,
                "expression": expression[:2000],
            }
            try:
                value = ast.literal_eval(expression)
                row["literal_type"] = type(value).__name__
                if isinstance(value, (str, int, float, bool, type(None))):
                    row["literal_value"] = value
                elif isinstance(value, (tuple, list)) and len(value) <= 64:
                    row["literal_value"] = value
            except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
                row["literal_type"] = "expression"
            if name in ("fields", "_fields", "FIELDS") or "OrderedDict" in expression:
                field_names = re.findall(r"""[(,]\s*(['"])([A-Za-z_]\w*)\1\s*,""", expression)
                if field_names:
                    row["field_names"] = list(dict.fromkeys(item[1] for item in field_names))
                    row["classification"] = "field_registry"
            elif name.isupper():
                row["classification"] = "class_constant_or_enum_member"
            else:
                row["classification"] = "class_attribute"
            result.append(row)
    return result


def _source_api_metadata(source, symbols):
    """Summarize reflection, descriptors, serialization and binary format hints."""
    inspect_names = set(re.findall(
        r"\binspect\.([A-Za-z_]\w*)\s*\(", source
    ))
    inspect_names.update(re.findall(
        r"^\s*from\s+inspect\s+import\s+([A-Za-z_]\w*)", source, re.M
    ))
    if re.search(r"^\s*import\s+inspect\b", source, re.M):
        inspect_names.add("inspect")
    descriptor_methods = sorted(set(
        symbol.get("name") for symbol in symbols
        if symbol.get("name") in ("__get__", "__set__", "__delete__", "__set_name__")
    ))
    property_names = sorted(set(
        symbol.get("name") for symbol in symbols if symbol.get("is_property")
    ))
    namedtuple_calls = len(re.findall(r"\bnamedtuple\s*\(", source))
    namedtuple_definitions = []
    namedtuple_pattern = re.compile(
        r"""(?m)^\s*([A-Za-z_]\w*)\s*=\s*(?:collections\.)?namedtuple\s*\(\s*(['"])(.*?)\2\s*,\s*(\[[^\]]*\]|\([^)]*\)|(['"])[^'"]*\5)"""
    )
    for match in namedtuple_pattern.finditer(source):
        field_expression = match.group(4)
        try:
            field_values = ast.literal_eval(field_expression)
        except (ValueError, SyntaxError, TypeError):
            field_values = field_expression.strip("[]()'\"").replace(",", " ").split()
        if isinstance(field_values, str):
            field_values = re.split(r"[\s,]+", field_values.strip())
        if isinstance(field_values, (list, tuple)):
            namedtuple_definitions.append({
                "variable": match.group(1),
                "type_name": match.group(3),
                "fields": [str(value) for value in field_values],
                "line": source.count("\n", 0, match.start()) + 1,
            })
    struct_formats = []
    for match in re.finditer(
        r"\bstruct\.(?:pack|unpack|unpack_from|calcsize|Struct)\s*\(\s*(['\"])(.*?)\1",
        source, re.S
    ):
        value = match.group(2)
        if value not in struct_formats:
            struct_formats.append(value)
    schema_classes = sorted(set(
        symbol.get("name") for symbol in symbols
        if symbol.get("kind") == "class" and re.search(
            r"(?:Schema|Model|Config|Params|Request|Response|Data|Info|Descriptor|Command|Event|Component|Type)$",
            symbol.get("name", "")
        )
    ))
    return {
        "inspect_apis": sorted(inspect_names),
        "descriptor_protocol_methods": descriptor_methods,
        "property_declarations": property_names,
        "namedtuple_factory_calls": namedtuple_calls,
        "namedtuple_definitions": namedtuple_definitions,
        "struct_format_strings": struct_formats,
        "schema_like_classes": schema_classes,
    }



def _static_contract_metadata(source, symbols, class_attributes, constants):
    """Extract declarative WoT contracts without evaluating source expressions."""
    classes = [item for item in symbols if item.get("kind") == "class"]
    attrs_by_owner = collections.defaultdict(list)
    for item in class_attributes:
        attrs_by_owner[item.get("owner")].append(item)

    enums = []
    descriptors = []
    schemas = []
    for cls in classes:
        bases = cls.get("bases", [])
        base_text = " ".join(bases)
        is_enum = bool(re.search(r"\b(?:Enum|IntEnum|Flag|IntFlag)\b", base_text))
        members = []
        for attr in attrs_by_owner.get(cls.get("qualname"), []):
            if attr.get("name", "").startswith("_"):
                continue
            if attr.get("classification") == "class_constant_or_enum_member":
                members.append({
                    "name": attr.get("name"), "expression": attr.get("expression"),
                    "literal_value": attr.get("literal_value"),
                    "line": attr.get("line"),
                })
        if is_enum or (members and re.search(r"(?:Enum|Status|State|Flags?)$", cls.get("name", ""))):
            enums.append({
                "name": cls.get("qualname"), "bases": bases,
                "kind": ("flag" if re.search(r"\b(?:Flag|IntFlag)\b", base_text)
                         or "FLAG" in cls.get("name", "").upper() else
                         "enum" if is_enum else "enum_like"),
                "members": members,
                "source_line": cls.get("line"),
            })
        protocol = [method for method in symbols
                    if method.get("owner") == cls.get("qualname")
                    and method.get("name") in ("__get__", "__set__", "__delete__", "__set_name__")]
        if protocol:
            descriptors.append({
                "name": cls.get("qualname"), "bases": bases,
                "protocol": [{"method": x.get("name"), "signature": x.get("signature"),
                              "line": x.get("line")} for x in protocol],
            })
        field_attrs = [x for x in attrs_by_owner.get(cls.get("qualname"), [])
                       if x.get("classification") == "field_registry" or x.get("name") in
                       ("fields", "FIELDS", "_fields", "__slots__")]
        if field_attrs or re.search(r"(?:Schema|Model|Serializable|Component|Params)$", cls.get("name", "")):
            schemas.append({
                "name": cls.get("qualname"), "bases": bases,
                "declarations": [{
                    "name": x.get("name"), "expression": x.get("expression"),
                    "field_names": x.get("field_names", []),
                    "literal_value": x.get("literal_value"), "line": x.get("line"),
                } for x in field_attrs],
            })

    serialization_fields = []
    factory_pattern = re.compile(
        r"\b([A-Za-z_]\w*(?:Field|field))\s*\(([^()\n]*(?:\([^()\n]*\)[^()\n]*)?)\)"
    )
    for match in factory_pattern.finditer(source):
        name = match.group(1)
        if not re.search(r"(?:Field|field)$", name):
            continue
        expr = match.group(2).strip()
        serialization_fields.append({
            "factory": name, "arguments": expr[:500],
            "line": source.count("\n", 0, match.start()) + 1,
        })

    model_field_types = sorted(set(re.findall(
        r"\b(?:Boolean|String|Number|Integer|Float|DateTime|Url|StrictEnum|IntEnum|StrEnum|Nested|List|Dict|Vector[234])\s*\(",
        source
    )))
    serializer_pairs = []
    serializer_names = sorted(set(re.findall(
        r"\b([A-Za-z_]\w*(?:Serializer|Deserializer|serializer|deserializer))\b", source
    )))
    for name in serializer_names:
        serializer_pairs.append(name)

    command_maps = []
    # Literal dictionaries only: ast.literal_eval never executes expressions.
    for match in re.finditer(r"(?m)^\s*([A-Z][A-Z0-9_]*(?:NAMES|COMMANDS|IDS|MAP))\s*=\s*(\{)", source):
        start = match.start(2)
        depth = 0
        quote = None
        escaped = False
        end = None
        for pos in range(start, min(len(source), start + 200000)):
            ch = source[pos]
            if quote:
                if escaped:
                    escaped = False
                elif ch == "\\":
                    escaped = True
                elif ch == quote:
                    quote = None
                continue
            if ch in ("'", '"'):
                quote = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    end = pos + 1
                    break
        if end is None:
            continue
        expression = source[start:end]
        try:
            value = ast.literal_eval(expression)
        except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
            continue
        if isinstance(value, dict) and len(value) <= 20000:
            pairs = []
            for key, val in value.items():
                if isinstance(key, (str, int)) and isinstance(val, (str, int)):
                    pairs.append({"key": key, "value": val})
            command_maps.append({
                "name": match.group(1), "line": source.count("\n", 0, match.start()) + 1,
                "entry_count": len(value), "literal_pairs": pairs[:5000],
            })

    event_names = sorted(set(
        re.findall(r"\b(?:EVENT_[A-Z0-9_]+|ON_[A-Z0-9_]+|[A-Z][A-Z0-9_]*_EVENT)\b", source)
    ))
    event_call_names = re.findall(r"\b(?:[A-Za-z_]\w*\.)*([A-Za-z_]\w*)\s*\(", source)
    event_calls = sorted(set(name for name in event_call_names if any(
        token in name.lower() for token in
        ("subscribe", "unsubscribe", "listener", "register", "dispatch", "fire", "notify")
    )))
    request_classes = []
    request_methods = []
    for cls in classes:
        name = cls.get("name", "")
        if re.search(r"(?:Requester|Request|Accessor|Service|Gateway|Provider)$", name):
            request_classes.append({"name": cls.get("qualname"), "bases": cls.get("bases", [])})
    for item in symbols:
        name = item.get("name", "")
        if item.get("kind") == "def" and re.search(
                r"(?:request|send|fetch|query|update|create|delete|cancel|subscribe)", name, re.I):
            request_methods.append({
                "owner": item.get("owner"), "name": name,
                "signature": item.get("signature"), "line": item.get("line"),
            })

    relation_hints = []
    for item in symbols:
        for base in item.get("bases", []):
            relation_hints.append({"kind": "inherits", "source": item.get("qualname"),
                                   "target": base, "line": item.get("line")})
        for decorator in item.get("decorators", []):
            relation_hints.append({"kind": "decorated_by", "source": item.get("qualname"),
                                   "target": decorator.lstrip("@"), "line": item.get("line")})
    for item in class_attributes:
        if item.get("classification") == "field_registry":
            relation_hints.append({"kind": "declares_fields", "source": item.get("owner"),
                                   "target": item.get("field_names", []), "line": item.get("line")})

    return {
        "enums": enums,
        "serialization_fields": serialization_fields,
        "model_field_types": model_field_types,
        "schemas": schemas,
        "serializer_symbols": serializer_pairs,
        "command_maps": command_maps,
        "event_names": event_names,
        "event_api_symbols": event_calls,
        "request_classes": request_classes,
        "request_methods": request_methods,
        "descriptors": descriptors,
        "relation_hints": relation_hints,
    }

def _archive_digest(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _directory_resource_inventory(roots):
    """Inventory configured local roots without following symlinks or executing content."""
    resources = []
    counts = collections.Counter()
    visited = 0
    total_bytes = 0
    fingerprints = []
    for root_value in roots or []:
        root = Path(root_value).expanduser()
        if not root.is_dir():
            fingerprints.append({"root": str(root.resolve()), "available": False,
                                 "file_count": 0, "fingerprint": None})
            continue
        root_digest = hashlib.sha256()
        root_file_count = 0
        for current, dirs, files in os.walk(str(root), followlinks=False):
            dirs[:] = sorted(
                name for name in dirs
                if name not in (".git", "__pycache__", ".svn")
                and not (Path(current) / name).is_symlink()
            )
            for name in sorted(files):
                path = Path(current) / name
                if path.is_symlink():
                    continue
                visited += 1
                if visited > MAX_ARCHIVE_ENTRIES:
                    return resources, dict(sorted(counts.items())), visited - 1
                try:
                    stat = path.stat()
                    size = stat.st_size
                    relative = path.relative_to(root).as_posix()
                except OSError:
                    continue
                root_digest.update(("%s\\0%d\\0%d\\n" % (relative, size, getattr(stat, "st_mtime_ns", int(stat.st_mtime * 1000000000)))).encode("utf-8", "replace"))
                root_file_count += 1
                suffix = path.suffix.lower()
                item = {
                    "path": relative,
                    "extension": suffix or "[no extension]",
                    "bytes": size,
                    "sha256": None,
                    "container": str(root.name),
                    "classification": "text" if suffix in TEXT_EXTENSIONS else "binary_or_unknown",
                }
                if size <= MAX_RESOURCE_BYTES and total_bytes + size <= MAX_RESOURCE_TOTAL_BYTES:
                    digest = hashlib.sha256()
                    preview = b""
                    try:
                        with path.open("rb") as stream:
                            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                                digest.update(chunk)
                                if suffix in TEXT_EXTENSIONS and len(preview) < MAX_TEXT_PREVIEW_BYTES:
                                    preview += chunk[:MAX_TEXT_PREVIEW_BYTES - len(preview)]
                        item["sha256"] = digest.hexdigest()[:20]
                        total_bytes += size
                        if suffix in TEXT_EXTENSIONS and preview:
                            decoded = preview.decode("utf-8-sig", "replace")
                            controls = sum(1 for ch in decoded if ord(ch) < 32 and ch not in "\\n\\r\\t")
                            if controls < max(1, len(decoded) // 100):
                                item["preview"] = decoded[:MAX_TEXT_PREVIEW_CHARS]
                                item["preview_truncated"] = size > len(preview)
                    except OSError:
                        item["inventory_error"] = "read_error"
                else:
                    item["inventory_error"] = "size_or_total_hash_budget_exceeded"
                resources.append(item)
                counts[item["extension"]] += 1
        fingerprints.append({
            "root": str(root.resolve()), "available": True,
            "file_count": root_file_count, "fingerprint": root_digest.hexdigest(),
        })
    return resources, dict(sorted(counts.items())), visited, fingerprints


def build(zip_path, output, resource_roots=None):
    zip_path = Path(zip_path)
    output = Path(output)
    modules = {}
    reverse = collections.defaultdict(set)
    roots = collections.Counter()
    skipped = 0
    total_source_bytes = 0
    resources = []
    resource_counts = collections.Counter()
    total_resource_bytes = 0
    seen_entries = 0

    with zipfile.ZipFile(str(zip_path)) as archive:
        infos = sorted(archive.infolist(), key=lambda info: info.filename)
        for info in infos:
            if info.is_dir():
                continue
            seen_entries += 1
            if seen_entries > MAX_ARCHIVE_ENTRIES:
                raise ValueError("archive entry limit exceeded (%d)" % MAX_ARCHIVE_ENTRIES)
            safe_name = _safe_member_name(info.filename)
            if not safe_name:
                skipped += 1
                continue
            module = _module_name(safe_name)
            suffix = Path(safe_name).suffix.lower()
            resource = {
                "path": safe_name,
                "extension": suffix or "[no extension]",
                "bytes": info.file_size,
                "sha256": None,
                "container": zip_path.name,
                "classification": "text" if suffix in TEXT_EXTENSIONS else "binary_or_unknown",
            }
            compression_ratio = (info.file_size / float(info.compress_size)
                                 if info.compress_size else 0.0)
            if info.file_size > MAX_RESOURCE_BYTES:
                resource["inventory_status"] = "metadata_only_file_size_limit"
            elif compression_ratio > MAX_COMPRESSION_RATIO:
                resource["inventory_status"] = "metadata_only_compression_ratio_limit"
            elif total_resource_bytes + info.file_size > MAX_RESOURCE_TOTAL_BYTES:
                resource["inventory_status"] = "metadata_only_total_hash_budget"
            else:
                total_resource_bytes += info.file_size
                digest = hashlib.sha256()
                preview = b""
                with archive.open(info, "r") as resource_stream:
                    remaining = info.file_size
                    while remaining:
                        chunk = resource_stream.read(min(1024 * 1024, remaining))
                        if not chunk:
                            break
                        digest.update(chunk)
                        if suffix in TEXT_EXTENSIONS and len(preview) < MAX_TEXT_PREVIEW_BYTES:
                            preview += chunk[:MAX_TEXT_PREVIEW_BYTES - len(preview)]
                        remaining -= len(chunk)
                resource["sha256"] = digest.hexdigest()[:20]
                if suffix in TEXT_EXTENSIONS and preview:
                    decoded = preview.decode("utf-8-sig", "replace")
                    controls = sum(1 for ch in decoded if ord(ch) < 32 and ch not in "\\n\\r\\t")
                    if controls < max(1, len(decoded) // 100):
                        resource["preview"] = decoded[:MAX_TEXT_PREVIEW_CHARS]
                        resource["preview_truncated"] = info.file_size > len(preview)
            resources.append(resource)
            resource_counts[resource["extension"]] += 1
            if not module:
                if suffix == ".py":
                    skipped += 1
                continue
            if info.file_size > MAX_SOURCE_BYTES:
                skipped += 1
                continue
            total_source_bytes += info.file_size
            if total_source_bytes > MAX_TOTAL_SOURCE_BYTES:
                raise ValueError("total source byte limit exceeded (%d)" % MAX_TOTAL_SOURCE_BYTES)
            # Deterministic collision handling: first sorted archive path wins.
            if module in modules:
                skipped += 1
                continue
            raw = archive.read(info)
            source = raw.decode("utf-8-sig", "replace")
            is_package = safe_name.endswith("/__init__.py")
            imports = _imports(source, module, is_package)
            symbols = _symbols(source)
            constants = _module_constants(source)
            class_attributes = _class_attributes(source, symbols)
            api_metadata = _source_api_metadata(source, symbols)
            contract_metadata = _static_contract_metadata(source, symbols, class_attributes, constants)
            module_doc = _extract_docstring(source.splitlines(), 0)
            root = safe_name.split("/")
            if root[0] == "scripts":
                rel = "/".join(root[1:])
            else:
                rel = safe_name
            modules[module] = {
                "path": rel,
                "bytes": info.file_size,
                "sha256": hashlib.sha256(raw).hexdigest()[:20],
                "imports": imports,
                "symbols": symbols,
                "constants": constants,
                "class_attributes": class_attributes,
                "api_metadata": api_metadata,
                "contract_metadata": contract_metadata,
                "symbol_count": len(symbols),
                "class_count": sum(1 for item in symbols if item.get("kind") == "class"),
                "function_count": sum(1 for item in symbols if item.get("kind") == "def"),
                "doc": module_doc,
            }
            roots[rel.split("/", 1)[0]] += 1
            for dependency in imports:
                reverse[dependency].add(module)

    for name, item in modules.items():
        item["imported_by_count"] = len(reverse.get(name, ()))
        item["imported_by_sample"] = sorted(reverse.get(name, ()))[:12]

    directory_resources, directory_counts, directory_seen, directory_sources = _directory_resource_inventory(resource_roots)
    resources.extend(directory_resources)
    for extension, count in directory_counts.items():
        resource_counts[extension] += count

    stat = zip_path.stat()
    payload = {
        "schema_version": 7,
        "source_archive": {
            "name": zip_path.name,
            "size_bytes": stat.st_size,
            "mtime_ns": stat.st_mtime_ns,
            "sha256": _archive_digest(zip_path),
        },
        "source_file_count": len(modules),
        "skipped_file_count": skipped,
        "resource_count": len(resources),
        "resource_extension_counts": dict(sorted(resource_counts.items())),
        "directory_resource_count": len(directory_resources),
        "directory_resource_files_seen": directory_seen,
        "directory_sources": directory_sources,
        "resources": resources,
        "roots": dict(sorted(roots.items())),
        "modules": dict(sorted(modules.items())),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + ".tmp")
    try:
        with open(temporary, "wb") as target:
            with gzip.GzipFile(fileobj=target, mode="wb", compresslevel=6, mtime=0) as stream:
                stream.write(json.dumps(payload, ensure_ascii=True, sort_keys=True,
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zip", help="local decompiled source archive, normally reference/scripts.zip")
    parser.add_argument("output", help="generated local gzip catalog")
    parser.add_argument("--root", action="append", default=[],
                        help="additional local resource root to inventory (repeatable)")
    args = parser.parse_args()
    try:
        result = build(args.zip, args.output, args.root)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.exit(2, "Cannot build client reference catalog: %s\n" % exc)
    print("Indexed %d client Python modules and %d resource entries; skipped %d entries." %
          (result["source_file_count"], result["resource_count"], result["skipped_file_count"]))
    print("Resource extensions: %s" % json.dumps(result["resource_extension_counts"], sort_keys=True))
    print("Additional directory resources: %d" % result["directory_resource_count"])
    print("Roots: %s" % json.dumps(result["roots"], sort_keys=True))
    print("Source ZIP SHA-256: %s" % result["source_archive"]["sha256"])
