"""Project-local resource workspace and safe package-member extraction.

The installed WoT client is a read-only source. All extracted members are
written below the project's res/ directory while preserving their virtual
paths. This module deliberately does not guess undocumented BigWorld .pkg
container layouts: a format adapter must supply a member stream.
"""
import hashlib
import json
import os
import re
import shutil
import tempfile
import time
import zipfile
from pathlib import Path


def workspace_root(main_file):
    """Return the stable res/ directory beside main.py."""
    return Path(main_file).resolve().parent / "res"


def _safe_relative_path(value):
    text = str(value).replace("\\", "/").strip()
    if not text or "\x00" in text:
        raise ValueError("Empty or invalid package member path")
    if text.startswith("/") or re.match(r"^[A-Za-z]:", text):
        raise ValueError("Absolute package member paths are not allowed")
    parts = [part for part in text.split("/") if part not in ("", ".")]
    if not parts or any(part == ".." for part in parts):
        raise ValueError("Unsafe package member path: %s" % text)
    if any(":" in part for part in parts):
        raise ValueError("Drive or stream syntax is not allowed in member paths")
    return Path(*parts), "/".join(parts)


def _inside(root, path):
    root = os.path.normcase(os.path.realpath(str(root)))
    path = os.path.normcase(os.path.realpath(str(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _sha256_file(path):
    digest = hashlib.sha256()
    with open(str(path), "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _portable_package_source(package_source):
    """Return a useful package label without leaking a machine-specific path."""
    value = str(package_source).replace("\\", "/")
    parts = [part for part in value.split("/") if part]
    lowered = [part.lower() for part in parts]
    for index in range(len(lowered) - 1):
        if lowered[index:index + 2] == ["res", "packages"]:
            return "client:res/packages/" + "/".join(parts[index + 2:])
    name = parts[-1] if parts else "unknown.pkg"
    return "external-package:" + name


def normalize_decompiled_python27_source(source):
    """Remove uncompyle6's synthetic final module-level return only."""
    lines = source.splitlines()
    last = len(lines) - 1
    while last >= 0 and not lines[last].strip():
        last -= 1
    removed = False
    if (last >= 0 and lines[last].strip() == "return" and
            not lines[last].startswith((" ", "\t"))):
        del lines[last]
        removed = True
    return "\n".join(lines).rstrip() + "\n", removed


def validate_python27_source(source):
    """Parse client source using the legacy grammar, never Python 3 compile()."""
    try:
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            from lib2to3 import pygram, pytree
            from lib2to3.pgen2 import driver
        parser = driver.Driver(pygram.python_grammar, convert=pytree.convert)
        parser.parse_string(source if source.endswith("\n") else source + "\n")
        return {"valid": True, "validator": "lib2to3-python-grammar", "error": None}
    except Exception as exc:
        return {"valid": False, "validator": "lib2to3-python-grammar",
                "error": "%s: %s" % (type(exc).__name__, exc)}


def package_member_project_path(package_path, member_path):
    """Return the complete virtual path stored inside a package.

    Package names and internal directory names are independent. Preserve
    every path component exactly as it appears inside the package.
    """
    unused, normalized = _safe_relative_path(member_path)
    return normalized


def install_package_member(res_root, package_source, member_path, source,
                           overwrite=False, project_path=None):
    """Atomically extract one package member under its project-relative path.

    member_path records the path inside the archive. project_path optionally
    supplies a normalized destination path when the archive has a redundant
    top-level directory matching the package name.
    """
    root = Path(res_root).resolve()
    relative, normalized = _safe_relative_path(member_path)
    project_relative, project_normalized = _safe_relative_path(
        project_path if project_path is not None else member_path)
    root.mkdir(parents=True, exist_ok=True)
    target = (root / project_relative).resolve()
    if not _inside(root, target):
        raise ValueError("Package member escapes project res/")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and not overwrite:
        raise FileExistsError("Destination already exists: %s" % target)

    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_member_", suffix=".tmp", dir=str(target.parent))
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "wb") as output:
            if isinstance(source, (bytes, bytearray)):
                output.write(source)
            else:
                shutil.copyfileobj(source, output, 1024 * 1024)
            output.flush()
            os.fsync(output.fileno())
        digest = _sha256_file(temporary)
        if target.exists() and not overwrite:
            raise FileExistsError("Destination already exists: %s" % target)
        os.replace(str(temporary), str(target))
    except Exception:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise

    manifest = root / "_source_manifest.jsonl"
    row = {
        "project_path": project_normalized,
        "source_kind": "package_member",
        "package_source": _portable_package_source(package_source),
        "member_path": normalized,
        "size": int(target.stat().st_size),
        "sha256": digest,
        "extracted_at": int(time.time()),
        "status": "extracted"
    }
    with manifest.open("a", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    return {"path": str(target), "relative_path": project_normalized,
            "member_path": normalized,
            "size": row["size"], "sha256": digest}


def _format_xml_four_spaces(data):
    """Format XML without changing BigWorld DataSection scalar semantics.

    Structural sections (children but no scalar value) receive four-space
    indentation. Mixed sections keep their scalar immediately after the
    opening tag and keep child sections adjacent: adding whitespace there
    would become part of the DataSection scalar or create a second text run.
    Leaf values and xml:space="preserve" subtrees are left untouched.
    """
    import io
    import xml.etree.ElementTree as ET

    namespace_map = []
    for unused_event, namespace in ET.iterparse(
            io.BytesIO(data), events=("start-ns",)):
        prefix, uri = namespace
        namespace_map.append((prefix, uri))
        if prefix not in ("xml", "xmlns"):
            ET.register_namespace(prefix, uri)

    root = ET.fromstring(data)

    def namespace_is_used(uri):
        for node in root.iter():
            if isinstance(node.tag, str) and node.tag.startswith("{%s}" % uri):
                return True
            for attribute_name in node.attrib:
                if attribute_name.startswith("{%s}" % uri):
                    return True
        return False

    for prefix, uri in namespace_map:
        if prefix in ("xml", "xmlns") or namespace_is_used(uri):
            continue
        declaration = "xmlns" if not prefix else "xmlns:" + prefix
        root.set(declaration, uri)

    def format_element(element, depth, inherited_preserve=False):
        space = element.attrib.get(
            "{http://www.w3.org/XML/1998/namespace}space")
        preserve = inherited_preserve
        if space == "preserve":
            preserve = True
        elif space == "default":
            preserve = False

        children = list(element)
        if not children or preserve:
            return

        # DataSection trims edge whitespace when reading scalar values.
        # Whitespace-only text is structural indentation, not a scalar.
        has_scalar = bool(element.text and element.text.strip())

        for child in children:
            format_element(child, depth + 1, preserve)

        if has_scalar:
            # Do not add a newline after own scalar or between child sections.
            for child in children:
                if child.tail is not None and child.tail.strip():
                    raise ValueError(
                        "Text after a child section is not supported by BigWorld DataSection")
                child.tail = None
            return

        child_indent = "\n" + "    " * (depth + 1)
        closing_indent = "\n" + "    " * depth
        element.text = child_indent

        for child in children:
            tail = child.tail
            if tail is not None and tail.strip():
                raise ValueError(
                    "Text between child sections is not supported by BigWorld DataSection")
            child.tail = child_indent
        if children[-1].tail is None or not children[-1].tail.strip():
            children[-1].tail = closing_indent

    format_element(root, 0)
    return ET.tostring(root, encoding="utf-8", xml_declaration=False)


PACKED_SECTION_MAGIC = 0x62A14E45


def decode_packed_section_bytes(data, root_name="root"):
    """Decode the BigWorld PackedSection v0 representation to plain XML."""
    import struct
    import xml.etree.ElementTree as ET

    def fail(message):
        raise ValueError("PackedSection decode failed: " + message)

    if len(data) < 5 or struct.unpack("<I", data[:4])[0] != PACKED_SECTION_MAGIC:
        return None
    version = data[4]
    if version != 0:
        fail("unsupported version %d" % version)

    pos = 5
    names = []
    while True:
        if pos >= len(data):
            fail("string table terminator is missing")
        end = data.find(b"\x00", pos)
        if end < 0:
            fail("truncated string table")
        if end == pos:
            pos += 1
            break
        try:
            names.append(data[pos:end].decode("utf-8", "strict"))
        except UnicodeDecodeError as exc:
            fail("invalid UTF-8 in string table: %s" % exc)
        pos = end + 1

    def scalar(value_type, raw):
        if value_type == 1:
            return raw.decode("utf-8", "strict")
        if value_type == 2:
            formats = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
            if len(raw) not in formats:
                fail("invalid integer size %d" % len(raw))
            return "0" if not raw else str(struct.unpack(formats[len(raw)], raw)[0])
        if value_type == 3:
            if not raw or len(raw) % 4:
                fail("invalid float payload")
            values = struct.unpack("<" + "f" * (len(raw) // 4), raw)
            return " ".join("%.9g" % value for value in values)
        if value_type == 4:
            if len(raw) not in (0, 1):
                fail("invalid boolean payload")
            return "true" if raw and raw[0] else "false"
        if value_type == 5:
            import base64
            return base64.b64encode(raw).decode("ascii")
        if value_type == 6:
            fail("encrypted value is unsupported")
        fail("unknown scalar type %d" % value_type)

    def parse_node(offset, limit, tag, depth):
        if depth > 256 or offset < 0 or offset + 6 > limit:
            fail("invalid node boundary or excessive nesting")
        child_count, descriptor = struct.unpack("<HI", data[offset:offset + 6])
        own_length = descriptor & 0x0fffffff
        own_type = descriptor >> 28
        records_start = offset + 6
        records_end = records_start + child_count * 6
        if records_end > limit or own_length > limit - records_end:
            fail("node payload exceeds boundary")
        element = ET.Element(tag)
        if own_length:
            element.text = scalar(own_type, data[records_end:records_end + own_length])
        elif own_type not in (0, 1, 2, 3, 4, 5):
            fail("invalid node value type %d" % own_type)
        cursor = records_end + own_length
        payload_base = records_end
        for index in range(child_count):
            record = records_start + index * 6
            name_index, child_descriptor = struct.unpack("<HI", data[record:record + 6])
            child_end = payload_base + (child_descriptor & 0x0fffffff)
            child_type = child_descriptor >> 28
            if name_index >= len(names) or child_end < cursor or child_end > limit:
                fail("invalid child name index or offset")
            if child_type == 0:
                child, consumed = parse_node(cursor, child_end, names[name_index], depth + 1)
                if consumed != child_end:
                    fail("nested section length mismatch")
            else:
                child_name = names[name_index]
                child_value = scalar(child_type, data[cursor:child_end])
                # PackedSection stores namespace declarations as scalar
                # entries. They are XML namespace attributes, not DataSection
                # child elements; emitting them as tags creates unbound-prefix
                # parse errors for names such as xmlref.
                if child_name == "xmlns" or child_name.startswith("xmlns:"):
                    element.set(child_name, child_value)
                    cursor = child_end
                    continue
                child = ET.Element(child_name)
                child.text = child_value
            element.append(child)
            cursor = child_end
        return element, cursor

    root, consumed = parse_node(pos, len(data), root_name, 0)
    if consumed != len(data):
        fail("unexpected trailing bytes")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def decode_packed_section_metadata(data):
    """Decode PackedSection v0 to a lossless raw-byte metadata tree.

    The parser is adapted from the legacy model/visual_processed workers:
    it detects both child-record layouts (HI and IH), retains every scalar's
    original type and bytes, and preserves bytes following the root node.
    """
    import base64
    import struct

    if len(data) < 11 or struct.unpack_from("<I", data, 0)[0] != PACKED_SECTION_MAGIC:
        raise ValueError("Input is not a complete PackedSection file")
    version = data[4]
    if version != 0:
        raise ValueError("Unsupported PackedSection version %d" % version)

    position = 5
    string_table = []
    table_bytes = 0
    while True:
        if position >= len(data):
            raise ValueError("PackedSection string table terminator is missing")
        end = data.find(b"\x00", position)
        if end < 0:
            raise ValueError("PackedSection string table is truncated")
        if end == position:
            position += 1
            break
        table_bytes += end - position + 1
        if table_bytes > 64 * 1024 * 1024:
            raise ValueError("PackedSection string table exceeds 64 MiB")
        string_table.append(data[position:end].decode("utf-8", "strict"))
        if len(string_table) > 65536:
            raise ValueError("PackedSection string table exceeds uint16 indices")
        position = end + 1

    def parse_node(offset, limit, layout, depth, counter):
        if depth > 256:
            raise ValueError("PackedSection nesting depth exceeds 256")
        counter[0] += 1
        if counter[0] > 1000000:
            raise ValueError("PackedSection node count exceeds 1,000,000")
        if offset < 0 or offset + 6 > limit or limit > len(data):
            raise ValueError("Invalid PackedSection node boundary")

        child_count, own_descriptor = struct.unpack_from("<HI", data, offset)
        own_type = (own_descriptor >> 28) & 0x0F
        own_length = own_descriptor & 0x0FFFFFFF
        records_start = offset + 6
        payload_start = records_start + child_count * 6
        if payload_start > limit or own_length > limit - payload_start:
            raise ValueError("PackedSection node payload exceeds its boundary")

        own_raw = data[payload_start:payload_start + own_length]
        cursor = payload_start + own_length
        previous_end = own_length
        node = {
            "node_kind": "section",
            "type": own_type,
            "data_b64": base64.b64encode(own_raw).decode("ascii"),
            "children": []
        }

        for index in range(child_count):
            record = records_start + index * 6
            if layout == "HI":
                child_name_index, child_descriptor = struct.unpack_from(
                    "<HI", data, record)
            else:
                child_descriptor, child_name_index = struct.unpack_from(
                    "<IH", data, record)
            child_type = (child_descriptor >> 28) & 0x0F
            relative_end = child_descriptor & 0x0FFFFFFF
            if child_name_index >= len(string_table):
                raise ValueError("PackedSection child name index is out of range")
            if relative_end < previous_end:
                raise ValueError("PackedSection child offsets are not monotonic")
            child_end = payload_start + relative_end
            if child_end < cursor or child_end > limit:
                raise ValueError("PackedSection child payload is outside parent")

            if child_type == 0:
                child, consumed = parse_node(
                    cursor, child_end, layout, depth + 1, counter)
                if consumed != child_end:
                    raise ValueError("PackedSection nested section size mismatch")
            else:
                raw = data[cursor:child_end]
                child = {
                    "node_kind": "value",
                    "type": child_type,
                    "data_b64": base64.b64encode(raw).decode("ascii"),
                    "children": []
                }
            child["name_index"] = child_name_index
            node["children"].append(child)
            cursor = child_end
            previous_end = relative_end

        return node, cursor

    failures = []
    for layout in ("HI", "IH"):
        counter = [0]
        try:
            root, consumed = parse_node(position, len(data), layout, 0, counter)
            trailing = data[consumed:]
            return {
                "format": "BigWorld PackedSection raw metadata",
                "version": version,
                "record_layout": layout,
                "string_table": string_table,
                "root": root,
                "trailing_b64": base64.b64encode(trailing).decode("ascii"),
                "source_size": len(data),
                "node_count": counter[0]
            }
        except (ValueError, struct.error, IndexError) as exc:
            failures.append("%s: %s" % (layout, exc))
    raise ValueError("Unable to parse PackedSection using HI or IH layout: " +
                     "; ".join(failures))


def encode_packed_section_metadata(metadata):
    """Rebuild PackedSection from lossless raw metadata without type inference."""
    import base64
    import struct

    if metadata.get("format") != "BigWorld PackedSection raw metadata":
        raise ValueError("Unsupported PackedSection metadata format")
    version = metadata.get("version", 0)
    if not isinstance(version, int) or version != 0:
        raise ValueError("Unsupported PackedSection version %r" % (version,))
    layout = metadata.get("record_layout", "HI")
    if layout not in ("HI", "IH"):
        raise ValueError("Unsupported PackedSection child record layout")

    string_table = list(metadata.get("string_table", []))
    if len(string_table) > 65536:
        raise ValueError("PackedSection string table exceeds uint16 indices")
    encoded_names = []
    for name in string_table:
        if not isinstance(name, str) or "\x00" in name:
            raise ValueError("Invalid PackedSection string table entry")
        encoded_names.append(name.encode("utf-8"))

    def raw_bytes(value):
        try:
            return base64.b64decode(value.encode("ascii"), validate=True)
        except (AttributeError, UnicodeEncodeError, ValueError) as exc:
            raise ValueError("Invalid base64 PackedSection payload: %s" % exc)

    def write_node(node, depth=0):
        if depth > 256:
            raise ValueError("PackedSection nesting exceeds 256 levels")
        children = list(node.get("children", []))
        if len(children) > 65535:
            raise ValueError("PackedSection node has more than 65535 children")
        own_type = node.get("type")
        if not isinstance(own_type, int) or not 0 <= own_type <= 15:
            raise ValueError("Invalid PackedSection node type")
        own_raw = raw_bytes(node.get("data_b64", ""))
        if len(own_raw) > 0x0FFFFFFF:
            raise ValueError("PackedSection scalar exceeds 28-bit descriptor limit")

        records = []
        payloads = [own_raw]
        current_offset = len(own_raw)
        for child in children:
            name_index = child.get("name_index")
            if name_index is None:
                name = child.get("name")
                if not isinstance(name, str) or "\x00" in name:
                    raise ValueError("PackedSection child name is invalid")
                try:
                    name_index = string_table.index(name)
                except ValueError:
                    if len(string_table) >= 65536:
                        raise ValueError("PackedSection string table is full")
                    name_index = len(string_table)
                    string_table.append(name)
                    encoded_names.append(name.encode("utf-8"))
            if not isinstance(name_index, int) or not 0 <= name_index < len(string_table):
                raise ValueError("PackedSection child name index is invalid")

            child_type = child.get("type")
            if not isinstance(child_type, int) or not 0 <= child_type <= 15:
                raise ValueError("Invalid PackedSection child type")
            is_section = child.get("node_kind") == "section" or (
                "node_kind" not in child and child_type == 0)
            if is_section:
                child_type = 0
                child_raw = write_node(child, depth + 1)
            else:
                child_raw = raw_bytes(child.get("data_b64", ""))
            current_offset += len(child_raw)
            if current_offset > 0x0FFFFFFF:
                raise ValueError("PackedSection node payload exceeds 28-bit limit")
            descriptor = (child_type << 28) | current_offset
            record = (struct.pack("<HI", name_index, descriptor)
                      if layout == "HI" else
                      struct.pack("<IH", descriptor, name_index))
            records.append(record)
            payloads.append(child_raw)

        header = struct.pack(
            "<HI", len(children), (own_type << 28) | len(own_raw))
        return header + b"".join(records) + b"".join(payloads)

    root_raw = write_node(metadata["root"])
    table = b"".join(name + b"\x00" for name in encoded_names) + b"\x00"
    trailing = raw_bytes(metadata.get("trailing_b64", ""))
    return (struct.pack("<I", PACKED_SECTION_MAGIC) + bytes((version,)) +
            table + root_raw + trailing)


def _legacy_packed_value(type_id, raw):
    """Build the legacy typed-worker scalar while retaining exact source bytes."""
    import base64
    import struct

    try:
        text_value = raw.decode("utf-8")
    except UnicodeDecodeError:
        text_value = raw.decode("latin1")

    def escaped(value):
        return (value.replace("\\", "\\\\").replace("\r", "\\r")
                .replace("\n", "\\n").replace("\t", "\\t"))

    kind = "unknown"
    value = escaped(text_value)
    if type_id == 1:
        kind = "string"
    elif type_id == 2 and len(raw) in (0, 1, 2, 4, 8):
        kind = "int"
        fmt = {1: "<b", 2: "<h", 4: "<i", 8: "<q"}.get(len(raw))
        value = "0" if not raw else str(struct.unpack(fmt, raw)[0])
    elif type_id == 3 and len(raw) in (4, 8, 12, 16, 48):
        kind = "float"
        values = struct.unpack("<" + "f" * (len(raw) // 4), raw)
        value = " ".join("%.9g" % item for item in values)
    elif type_id == 4 and len(raw) in (0, 1):
        kind = "bool"
        value = "false" if not raw or raw == b"\x00" else "true"
    elif type_id == 5:
        kind = "blob"
        value = base64.b64encode(raw).decode("ascii")
    encoded = base64.b64encode(raw).decode("ascii")
    return {
        "type": kind, "type_id": int(type_id), "value": value,
        "value_display": value, "original_value": value,
        "raw_base64": encoded
    }


def decode_packed_section_typed(data, resource_extension):
    """Legacy typed-JSON decode path for .model and .visual_processed."""
    import base64

    extension = str(resource_extension).lower()
    if extension not in (".model", ".visual_processed"):
        raise ValueError("Typed PackedSection decoding supports .model and .visual_processed")
    metadata = decode_packed_section_metadata(data)
    strings = metadata["string_table"]

    def convert(node, name="root"):
        type_id = node["type"]
        raw = base64.b64decode(node.get("data_b64", "").encode("ascii"))
        if node.get("node_kind") == "value":
            result = {"name": name, "node_kind": "value"}
            result.update(_legacy_packed_value(type_id, raw))
            return result
        result = {
            "name": name, "node_kind": "section", "type": "section",
            "type_id": 0, "children": []
        }
        if type_id != 0 or raw:
            result["self_value"] = _legacy_packed_value(type_id, raw)
        for child in node.get("children", []):
            child_name = strings[child["name_index"]]
            result["children"].append(convert(child, child_name))
        return result

    typed_root = convert(metadata["root"])
    if metadata.get("trailing_b64"):
        typed_root["trailing_base64"] = metadata["trailing_b64"]
    return {
        "format": "BigWorldPackedSection",
        "format_version": metadata["version"],
        "magic": "0x62A14E45",
        "record_layout": metadata["record_layout"],
        "resource_extension": extension,
        "source_size": len(data),
        "root": typed_root
    }


def _legacy_typed_value_bytes(item, warnings):
    import base64
    import struct

    kind = item.get("type", "unknown")
    type_id = int(item.get("type_id", -1))
    value = item.get("value", "")
    if item.get("original_value") is not None and value == item.get("original_value"):
        try:
            return type_id, base64.b64decode(
                item.get("raw_base64", "").encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid original scalar bytes: %s" % exc)

    def unescape(text):
        output, index = [], 0
        escapes = {"r": "\r", "n": "\n", "t": "\t", "\\": "\\"}
        while index < len(text):
            if text[index] == "\\" and index + 1 < len(text) and text[index + 1] in escapes:
                output.append(escapes[text[index + 1]])
                index += 2
            else:
                output.append(text[index])
                index += 1
        return "".join(output)
    raw_text = unescape(str(value)).encode("utf-8")
    if kind == "string" or type_id == 1:
        return 1, raw_text
    if kind == "int" or type_id == 2:
        number = int(value)
        for fmt, low, high in (
            ("<b", -128, 127), ("<h", -32768, 32767),
            ("<i", -2147483648, 2147483647),
            ("<q", -(1 << 63), (1 << 63) - 1)
        ):
            if low <= number <= high:
                return 2, struct.pack(fmt, number)
        raise ValueError("Integer is outside signed 64-bit range")
    if kind == "float" or type_id == 3:
        values = [float(part) for part in str(value).split()]
        if not values:
            raise ValueError("Float value is empty")
        return 3, struct.pack("<" + "f" * len(values), *values)
    if kind == "bool" or type_id == 4:
        normalized = str(value).lower()
        if normalized not in ("true", "false", "1", "0"):
            raise ValueError("Boolean must be true or false")
        return 4, b"\x01" if normalized in ("true", "1") else b"\x00"
    if kind == "blob" or type_id == 5:
        try:
            return 5, base64.b64decode(str(value).encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid blob base64: %s" % exc)
    if not 0 <= type_id <= 15 or type_id == 0:
        raise ValueError("Unknown PackedSection scalar type id")
    warnings.append("Edited UNKNOWN value encoded as UTF-8; binary semantics are unknown.")
    return type_id, raw_text


def encode_packed_section_typed(document, resource_extension=None):
    """Legacy typed-JSON encoder, preserving untouched scalar byte payloads."""
    import base64
    import struct

    if document.get("format") != "BigWorldPackedSection":
        raise ValueError("JSON is not a BigWorldPackedSection document")
    extension = str(resource_extension or document.get("resource_extension") or "").lower()
    if extension not in (".model", ".visual_processed"):
        raise ValueError("Typed PackedSection encoding supports .model and .visual_processed")
    declared = document.get("resource_extension")
    if declared not in (None, extension):
        raise ValueError("Typed JSON belongs to another resource type")
    layout = document.get("record_layout", "HI")
    if layout not in ("HI", "IH"):
        raise ValueError("Unsupported PackedSection child record layout")

    names, indexes, warnings = [], {}, []

    def name_index(name):
        if name not in indexes:
            if "\x00" in name:
                raise ValueError("PackedSection names cannot contain NUL")
            if len(names) >= 65536:
                raise ValueError("PackedSection string table exceeds uint16 indices")
            indexes[name] = len(names)
            names.append(name.encode("utf-8"))
        return indexes[name]

    def serialize(node, depth=0):
        if depth > 256:
            raise ValueError("PackedSection nesting exceeds 256 levels")
        children = list(node.get("children", []))
        own = node.get("self_value")
        own_type, own_raw = ((0, b"") if own is None else
                             _legacy_typed_value_bytes(own, warnings))
        if own_type < 0 or own_type > 15:
            raise ValueError("Invalid PackedSection own scalar type")
        records, payloads, total = [], [own_raw], len(own_raw)
        for child in children:
            idx = name_index(str(child.get("name", "")))
            if child.get("node_kind") == "value":
                child_type, child_raw = _legacy_typed_value_bytes(child, warnings)
            else:
                child_type, child_raw = 0, serialize(child, depth + 1)
            total += len(child_raw)
            if total > 0x0FFFFFFF:
                raise ValueError("PackedSection node exceeds 28-bit descriptor limit")
            descriptor = (child_type << 28) | total
            records.append(struct.pack("<HI", idx, descriptor) if layout == "HI"
                           else struct.pack("<IH", descriptor, idx))
            payloads.append(child_raw)
        if len(children) > 65535:
            raise ValueError("PackedSection node has more than 65535 children")
        return (struct.pack("<HI", len(children), (own_type << 28) | len(own_raw)) +
                b"".join(records) + b"".join(payloads))

    root_raw = serialize(document["root"])
    table = b"".join(item + b"\x00" for item in names) + b"\x00"
    trailing = base64.b64decode(
        document.get("root", {}).get("trailing_base64", "").encode("ascii"))
    packed = struct.pack("<IB", 0x62A14E45, 0) + table + root_raw + trailing
    return packed, warnings


def decode_visual_text_bytes(data):
    """Decode legacy .visual text/XML while retaining its exact source bytes."""
    import base64
    import xml.etree.ElementTree as ET

    if len(data) > 16 * 1024 * 1024:
        raise ValueError("Visual text resource exceeds the 16 MiB inspection limit")
    encoding = "utf-8"
    had_utf8_bom = data.startswith(b"\xef\xbb\xbf")
    try:
        value = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            value = data.decode("cp1252")
            encoding = "cp1252"
        except UnicodeDecodeError:
            value = data.decode("latin-1")
            encoding = "latin-1"
    result = {
        "format": "BigWorldVisualText",
        "encoding": encoding,
        "had_utf8_bom": had_utf8_bom,
        "text": value,
        "original_text": value,
        "raw_base64": base64.b64encode(data).decode("ascii"),
        "source_size": len(data)
    }
    try:
        root = ET.fromstring(value.encode("utf-8"))
        result["xml_valid"] = True
        result["root_tag"] = root.tag
    except ET.ParseError as exc:
        result["xml_valid"] = False
        result["xml_error"] = str(exc)
    return result


def encode_visual_text_document(document):
    """Re-encode .visual text; untouched documents reproduce source bytes exactly."""
    import base64

    if document.get("format") != "BigWorldVisualText":
        raise ValueError("JSON is not a BigWorldVisualText document")
    value = document.get("text")
    if not isinstance(value, str):
        raise ValueError(".visual text value must be a string")
    if value == document.get("original_text"):
        try:
            return base64.b64decode(
                document.get("raw_base64", "").encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid original .visual bytes: %s" % exc)
    encoding = document.get("encoding", "utf-8")
    if encoding == "utf-8":
        raw = value.encode("utf-8")
        return (b"\xef\xbb\xbf" + raw
                if document.get("had_utf8_bom") else raw)
    if encoding not in ("cp1252", "latin-1"):
        raise ValueError("Unsupported .visual text encoding")
    return value.encode(encoding, "strict")


def export_packed_metadata_resource(packed_path, destination_path=None,
                                    overwrite=False):
    """Write a raw metadata JSON sidecar beside a PackedSection resource."""
    import json
    import struct
    import os
    import tempfile
    from pathlib import Path

    source = Path(packed_path)
    destination = (Path(destination_path) if destination_path is not None else
                   source.with_name(source.name + ".packed.json"))
    if destination.exists() and not overwrite:
        raise FileExistsError(str(destination))
    packed_data = source.read_bytes()
    if (len(packed_data) < 5 or
            packed_data[:4] != struct.pack("<I", PACKED_SECTION_MAGIC)):
        return {"exported": False, "reason": "not_packed_section"}
    metadata = decode_packed_section_metadata(packed_data)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_metadata_", suffix=".tmp", dir=str(destination.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(metadata, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary_name, str(destination))
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise
    return {"exported": True, "path": str(destination.resolve())}


def encode_packed_metadata_resource(metadata_path, destination_path=None,
                                    overwrite=False):
    """Repack a .packed.json sidecar to its original PackedSection filename."""
    import json
    import os
    import tempfile
    from pathlib import Path

    source = Path(metadata_path)
    if destination_path is None:
        suffix = ".packed.json"
        if not source.name.lower().endswith(suffix):
            raise ValueError("Metadata filename must end with .packed.json")
        destination = source.with_name(source.name[:-len(suffix)])
    else:
        destination = Path(destination_path)
    if destination.exists() and not overwrite:
        raise FileExistsError(str(destination))
    with source.open("r", encoding="utf-8") as stream:
        metadata = json.load(stream)
    document_format = metadata.get("format")
    if document_format == "BigWorld PackedSection raw metadata":
        packed = encode_packed_section_metadata(metadata)
    elif document_format == "BigWorldPackedSection":
        extension = metadata.get("resource_extension")
        packed, warnings = encode_packed_section_typed(metadata, extension)
    elif document_format == "BigWorldVisualText":
        packed = encode_visual_text_document(metadata)
        warnings = []
    else:
        raise ValueError("Unsupported decoded resource JSON format")
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_repack_", suffix=".tmp", dir=str(destination.parent))
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(packed)
        os.replace(temporary_name, str(destination))
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise
    return {"encoded": True, "path": str(destination.resolve()),
            "bytes": len(packed)}


# PackedSection scalar type identifiers (BigWorld PackedSection v0).
PACKED_TYPE_DATA_SECTION = 0
PACKED_TYPE_STRING = 1
PACKED_TYPE_INT = 2
PACKED_TYPE_FLOAT = 3
PACKED_TYPE_BOOL = 4
PACKED_TYPE_BLOB = 5


def _infer_packed_xml_scalar(text):
    """Infer only canonical scalar spellings; otherwise preserve as STRING.

    XML does not carry BigWorld scalar type metadata. This conservative policy
    avoids converting values such as '001', '+01', or whitespace-padded text
    into a different value. Callers that need exact original types should keep
    the original PackedSection or supply a future explicit type sidecar.
    """
    import math
    import re
    import struct
    value = text if text is not None else ""
    if value == "true" or value == "false":
        return PACKED_TYPE_BOOL, b"\x01" if value == "true" else b"\x00"
    if re.match(r"^(?:0|-?[1-9][0-9]*)$", value):
        number = int(value, 10)
        if -2147483648 <= number <= 2147483647:
            return PACKED_TYPE_INT, struct.pack("<i", number)
    # Float inference is intentionally limited to canonical decimal/exponent
    # forms. Non-canonical numeric-looking strings remain strings.
    float_pattern = (
        r"^-?(?:(?:[0-9]+\\.[0-9]*|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?"
        r"|[0-9]+[eE][+-]?[0-9]+)$")
    if value and value == value.strip() and re.match(float_pattern, value):
        number = float(value)
        if math.isfinite(number):
            return PACKED_TYPE_FLOAT, struct.pack("<f", number)
    return PACKED_TYPE_STRING, value.encode("utf-8")


def encode_packed_section_bytes(xml_data):
    """Encode XML into BigWorld PackedSection v0.

    Supports ordered/repeated children, scalar-plus-children DataSections,
    empty sections, and xmlns declarations. Ordinary XML attributes and
    meaningful text between sibling sections are rejected because they have
    no equivalent in the DataSection model.
    """
    import base64
    import struct
    import xml.etree.ElementTree as ET

    if isinstance(xml_data, str):
        xml_bytes = xml_data.encode("utf-8")
    else:
        xml_bytes = bytes(xml_data)
    import io
    namespace_by_element = {}
    pending_namespaces = []
    root = None
    for event, value in ET.iterparse(
            io.BytesIO(xml_bytes), events=("start-ns", "start", "comment", "pi")):
        if event == "start-ns":
            pending_namespaces.append(value)
        elif event in ("comment", "pi"):
            raise ValueError("Comments and processing instructions are not DataSections")
        else:
            if root is None:
                root = value
            if pending_namespaces:
                namespace_by_element[id(value)] = list(pending_namespaces)
                pending_namespaces = []

    names = []
    name_indices = {}

    def add_name(name):
        if name not in name_indices:
            encoded = name.encode("utf-8")
            if b"\x00" in encoded:
                raise ValueError("PackedSection tag name contains a null byte")
            if len(names) >= 65535:
                raise ValueError("PackedSection has more than 65535 unique names")
            name_indices[name] = len(names)
            names.append(name)
        return name_indices[name]

    def scalar_for_element(element):
        # Namespace declarations are represented by PackedSection as scalar
        # child records, not as DataSection child elements.
        for attr_name in element.attrib:
            if attr_name != "xmlns" and not attr_name.startswith("xmlns:"):
                raise ValueError("PackedSection cannot preserve XML attribute %r" % attr_name)
        return _infer_packed_xml_scalar(element.text or "")

    def build_node(element):
        if not isinstance(element.tag, str):
            raise ValueError("Comments and processing instructions are not DataSections")
        tag = element.tag
        if tag.startswith("{"):
            raise ValueError("Namespaced element names are not supported by DataSection XML")
        children = list(element)
        own_type, own_data = scalar_for_element(element)
        child_records = []
        child_payloads = []
        payload_offset = len(own_data)

        # Namespace declarations are encoded as scalar children before the
        # regular child sections, matching the established WoT convention.
        namespace_items = []
        for prefix, uri in namespace_by_element.get(id(element), []):
            attr_name = "xmlns" if not prefix else "xmlns:" + prefix
            namespace_items.append((attr_name, uri))
        for attr_name, attr_value in element.attrib.items():
            if attr_name == "xmlns" or attr_name.startswith("xmlns:"):
                namespace_items.append((attr_name, attr_value))

        entries = [(name, value, None) for name, value in namespace_items]
        for child in children:
            if child.tail and child.tail.strip():
                raise ValueError(
                    "Text between child sections cannot be represented by DataSection")
            entries.append((child.tag, None, child))

        if len(entries) > 65535:
            raise ValueError("PackedSection node has more than 65535 children")

        for child_name, child_value, child_element in entries:
            name_index = add_name(child_name)
            if child_element is None:
                child_type, payload = _infer_packed_xml_scalar(child_value)
            else:
                nested_children = list(child_element)
                nested_has_namespace = bool(
                    namespace_by_element.get(id(child_element))) or any(
                    key == "xmlns" or key.startswith("xmlns:")
                    for key in child_element.attrib)
                if nested_children or nested_has_namespace:
                    child_type = PACKED_TYPE_DATA_SECTION
                    payload = build_node(child_element)
                else:
                    if child_element.attrib:
                        # A leaf may still carry namespace declarations.
                        if all(k == "xmlns" or k.startswith("xmlns:")
                               for k in child_element.attrib):
                            child_type = PACKED_TYPE_DATA_SECTION
                            payload = build_node(child_element)
                        else:
                            raise ValueError(
                                "PackedSection cannot preserve ordinary XML attributes")
                    else:
                        child_type, payload = _infer_packed_xml_scalar(child_element.text or "")
            payload_offset += len(payload)
            if payload_offset > 0x0FFFFFFF:
                raise ValueError("PackedSection node payload exceeds 28-bit descriptor limit")
            child_records.append(struct.pack("<HI", name_index,
                                             payload_offset | (child_type << 28)))
            child_payloads.append(payload)

        if len(own_data) > 0x0FFFFFFF:
            raise ValueError("PackedSection scalar exceeds 28-bit descriptor limit")
        header = struct.pack("<HI", len(entries), len(own_data) | (own_type << 28))
        return header + b"".join(child_records) + own_data + b"".join(child_payloads)

    # Collecting names occurs during recursive serialization, so the string
    # table must be built before the root payload is emitted. Build twice:
    # first pass reserves every child name, second pass creates descriptors.
    def collect(element):
        for prefix, unused_uri in namespace_by_element.get(id(element), []):
            add_name("xmlns" if not prefix else "xmlns:" + prefix)
        for key in element.attrib:
            if key == "xmlns" or key.startswith("xmlns:"):
                add_name(key)
        for child in list(element):
            add_name(child.tag)
            collect(child)

    collect(root)
    payload = build_node(root)
    table = b"".join(name.encode("utf-8") + b"\x00" for name in names) + b"\x00"
    return struct.pack("<I", PACKED_SECTION_MAGIC) + b"\x00" + table + payload


def encode_packed_resource(xml_path, destination_path, overwrite=False):
    """Encode one XML file and atomically publish a PackedSection v0 file."""
    from pathlib import Path
    source = Path(xml_path).resolve()
    destination = Path(destination_path).resolve()
    if not source.is_file():
        raise ValueError("XML source does not exist: %s" % source)
    if destination.exists() and not overwrite:
        raise FileExistsError("Destination already exists: %s" % destination)
    import xml.etree.ElementTree as ET
    packed = encode_packed_section_bytes(source.read_bytes())
    # Validate the produced stream through the production decoder before write.
    decoded = decode_packed_section_bytes(packed, root_name=ET.parse(str(source)).getroot().tag)
    ET.fromstring(decoded)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_packed_", suffix=".tmp", dir=str(destination.parent))
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(packed)
            stream.flush()
            os.fsync(stream.fileno())
        if destination.exists() and not overwrite:
            raise FileExistsError("Destination already exists: %s" % destination)
        os.replace(str(temporary), str(destination))
    except Exception:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise
    return {"encoded": True, "path": str(destination),
            "size": int(destination.stat().st_size),
            "format": "PackedSection-v0",
            "roundtrip_validated": True}


def decode_packed_resource(path, res_root, overwrite=False):
    """Decode an exported resource using its extension-specific codec.

    .model and .visual_processed are written as typed JSON sidecars;
    .visual is treated as text/XML and written as a lossless JSON sidecar.
    PackedSection XML decoding retains the existing staged XML behavior.
    """
    path = Path(path).resolve()
    root = Path(res_root).resolve()
    if not _inside(root, path) or not path.is_file():
        raise ValueError("Decode input must be an existing file inside project res/")
    raw = path.read_bytes()
    extension = path.suffix.lower()
    if extension in (".model", ".visual_processed", ".visual"):
        if extension == ".visual":
            document = decode_visual_text_bytes(raw)
        else:
            document = decode_packed_section_typed(raw, extension)
        decoded_path = path.with_name(path.name + ".packed.json")
        if decoded_path.exists() and not overwrite:
            raise FileExistsError(
                "Decoded destination already exists: %s" % decoded_path)
        payload = json.dumps(
            document, ensure_ascii=True, indent=2).encode("utf-8")
        fd, temporary_name = tempfile.mkstemp(
            prefix=".wot_resource_json_", suffix=".tmp",
            dir=str(path.parent))
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary_name, str(decoded_path))
        except Exception:
            try:
                os.unlink(temporary_name)
            except OSError:
                pass
            raise
        return {
            "decoded": True,
            "path": str(decoded_path),
            "source_path": str(path),
            "size": len(payload),
            "replaced_source": False,
            "typed_json": extension in (".model", ".visual_processed"),
            "visual_text_json": extension == ".visual",
            "manifest_warning": None
        }
    decoded = decode_packed_section_bytes(raw)
    if decoded is None:
        return {
            "decoded": False,
            "path": str(path),
            "reason": "not_packed_section"
        }

    ET = __import__("xml.etree.ElementTree", fromlist=["ElementTree"])
    # Parse before touching any destination. A malformed result must never
    # replace the successfully exported source bytes.
    ET.fromstring(decoded)
    # These resource types are decoded in place. The decoder never writes
    # directly to the source: it stages and validates a sibling temporary
    # file, then performs one atomic replacement. A failed decode therefore
    # leaves the original bytes untouched.
    replace_in_place = path.suffix.lower() in (
        ".xml", ".model", ".visual", ".visual_processed")
    if path.suffix.lower() == ".xml":
        decoded = _format_xml_four_spaces(decoded)
        ET.fromstring(decoded)

    decoded_path = path.with_name(path.stem + "_dec" + path.suffix)
    if not replace_in_place and decoded_path.exists() and not overwrite:
        raise FileExistsError(
            "Decoded destination already exists: %s" % decoded_path)

    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_decoded_", suffix=".tmp", dir=str(path.parent))
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(decoded)
            stream.flush()
            os.fsync(stream.fileno())

        # Validate the staged bytes from disk before publishing any result.
        ET.parse(str(temporary))
        decoded_size = int(temporary.stat().st_size)
        decoded_digest = _sha256_file(temporary)
        shutil.copystat(str(path), str(temporary))
        if replace_in_place:
            os.replace(str(temporary), str(path))
            final_path = path
        else:
            os.replace(str(temporary), str(decoded_path))
            final_path = decoded_path
    except Exception:
        try:
            if temporary.exists():
                temporary.unlink()
        except OSError:
            pass
        raise

    stale_sibling_removed = False
    stale_sibling_warning = None
    if replace_in_place and decoded_path.exists():
        try:
            decoded_path.unlink()
            stale_sibling_removed = True
        except OSError as exc:
            stale_sibling_warning = "%s: %s" % (type(exc).__name__, exc)

    decoded_project_path = final_path.relative_to(root).as_posix()

    relative_source = path.relative_to(root).as_posix()
    manifest = root / "_source_manifest.jsonl"
    row = {
        "source_kind": "decoded_package_member",
        "source_project_path": relative_source,
        "decoded_project_path": decoded_project_path,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "decoded_sha256": decoded_digest,
        "size": decoded_size,
        "decoded_at": int(time.time()),
        "decoder": "PackedSection-v0",
        "in_place_replacement": bool(replace_in_place),
        "temporary_dec_file_removed": bool(replace_in_place)
    }
    manifest_warning = stale_sibling_warning
    try:
        with manifest.open("a", encoding="utf-8", newline="") as stream:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    except OSError as exc:
        # A bookkeeping failure must not turn a successfully published decode
        # into a reported decode failure after the source has been replaced.
        manifest_warning = "%s: %s" % (type(exc).__name__, exc)

    return {
        "decoded": True,
        "path": str(final_path),
        "source_path": str(path),
        "size": decoded_size,
        "replaced_exported_xml": bool(path.suffix.lower() == ".xml"),
        "replaced_source": bool(replace_in_place),
        "stale_decoded_sibling_removed": stale_sibling_removed,
        "temporary_dec_path": None if replace_in_place else str(decoded_path),
        "manifest_warning": manifest_warning
    }


def decompile_pyc_resource(path, res_root, overwrite=False):
    """Decompile one Python 2.7/other supported .pyc using uncompyle6.

    The original bytecode is retained. Source is written atomically as a
    sibling .py file and never replaces an existing source file.
    """
    import io

    path = Path(path).resolve()
    root = Path(res_root).resolve()
    if not _inside(root, path) or not path.is_file():
        raise ValueError("Decompile input must be an existing file inside project res/")
    if path.suffix.lower() not in (".pyc", ".pyo"):
        return {"decompiled": False, "path": str(path),
                "reason": "not_python_bytecode"}

    output_path = path.with_suffix(".py")
    if output_path.exists() and not overwrite:
        raise FileExistsError(
            "Decompiled source destination already exists: %s" % output_path)

    try:
        from uncompyle6 import decompile_file
    except ImportError as exc:
        raise RuntimeError(
            "uncompyle6 is not installed in the Python 3.11 environment "
            "running WoT API Browser.") from exc

    buffer = io.StringIO()
    try:
        decompile_file(str(path), buffer)
    except Exception as exc:
        raise RuntimeError("uncompyle6 could not decompile %s: %s" %
                           (path.name, exc)) from exc
    source = buffer.getvalue()
    if not source.strip():
        raise RuntimeError("uncompyle6 returned empty source for %s" % path.name)

    source, module_return_removed = normalize_decompiled_python27_source(source)
    validation = validate_python27_source(source)

    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_decompiled_", suffix=".tmp", dir=str(path.parent))
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as stream:
            stream.write(source)
            if not source.endswith("\n"):
                stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        if output_path.exists() and not overwrite:
            raise FileExistsError(
                "Decompiled source destination already exists: %s" % output_path)
        os.replace(str(temporary), str(output_path))
    except Exception:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise

    relative_source = path.relative_to(root).as_posix()
    relative_output = output_path.relative_to(root).as_posix()
    manifest = root / "_source_manifest.jsonl"
    row = {
        "source_kind": "decompiled_python_bytecode",
        "source_project_path": relative_source,
        "decompiled_project_path": relative_output,
        "source_sha256": _sha256_file(path),
        "decompiled_sha256": _sha256_file(output_path),
        "size": int(output_path.stat().st_size),
        "decompiled_at": int(time.time()),
        "decompiler": "uncompyle6",
        "decompiler_runtime": "Python %d.%d" % (
            __import__("sys").version_info[0],
            __import__("sys").version_info[1]),
        "decompilation_valid": True,
        "module_level_return_removed": module_return_removed,
        "python27_compatible": validation["valid"],
        "python27_validator": validation["validator"],
        "python27_validation_error": validation["error"]
    }
    with manifest.open("a", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    return {
        "decompiled": True,
        "path": str(output_path),
        "source_path": str(path),
        "size": int(output_path.stat().st_size),
        "python27_compatible": validation["valid"],
        "python27_validation_error": validation["error"],
        "module_level_return_removed": module_return_removed
    }


def list_zip_members(package_path):
    """List uncompressed ZIP_STORED members without extracting them.

    WoT .pkg files are treated as ZIP-compatible containers with no compression.
    Non-ZIP packages or compressed members are reported as unsupported.
    """
    package_path = Path(package_path)
    if not zipfile.is_zipfile(str(package_path)):
        raise ValueError(
            "This container is not ZIP-compatible. A verified WoT PKG "
            "reader is required; the source package was not modified.")
    rows = []
    with zipfile.ZipFile(str(package_path), "r") as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            if info.compress_type != zipfile.ZIP_STORED:
                raise ValueError(
                    "WoT .pkg member is compressed; expected ZIP_STORED: %s" %
                    info.filename)
            relative, normalized = _safe_relative_path(info.filename)
            rows.append({
                "member_path": normalized,
                "size": int(info.file_size),
                "compressed_size": int(info.compress_size),
                "crc32": "%08x" % (info.CRC & 0xffffffff),
            })
    rows.sort(key=lambda row: row["member_path"].lower())
    return rows


def extract_zip_members(package_path, res_root, member_paths,
                        overwrite=False, max_member_bytes=536870912,
                        max_total_bytes=2147483648):
    """Extract only selected ZIP members after a complete safety preflight."""
    package_path = Path(package_path).resolve()
    root = Path(res_root).resolve()
    selected = set(_safe_relative_path(path)[1] for path in member_paths)
    if not selected:
        return []

    with zipfile.ZipFile(str(package_path), "r") as archive:
        matches = {}
        for info in archive.infolist():
            if info.is_dir():
                continue
            _, normalized = _safe_relative_path(info.filename)
            if normalized in selected:
                if info.compress_type != zipfile.ZIP_STORED:
                    raise ValueError(
                        "WoT .pkg member is compressed; expected ZIP_STORED: %s" %
                        normalized)
                if normalized in matches:
                    raise ValueError(
                        "Duplicate package member path: %s" % normalized)
                matches[normalized] = info

        missing = selected.difference(matches)
        if missing:
            raise ValueError(
                "Selected package members were not found: %s" %
                ", ".join(sorted(missing)))

        total_bytes = 0
        destination_keys = set()
        for normalized, info in matches.items():
            if info.file_size > int(max_member_bytes):
                raise ValueError(
                    "Package member exceeds configured size limit: %s" %
                    normalized)
            total_bytes += int(info.file_size)
            if total_bytes > int(max_total_bytes):
                raise ValueError(
                    "Selected package members exceed total extraction limit")
            project_member = package_member_project_path(
                package_path, normalized)
            relative, unused = _safe_relative_path(project_member)
            target = (root / relative).resolve()
            if not _inside(root, target):
                raise ValueError(
                    "Package member escapes project res/: %s" % normalized)
            destination_key = os.path.normcase(str(target))
            if destination_key in destination_keys:
                raise ValueError(
                    "Package members collide at destination: %s" % normalized)
            destination_keys.add(destination_key)
            if target.exists() and not overwrite:
                raise FileExistsError(
                    "Destination already exists: %s" % target)

        results = []
        for normalized in sorted(matches):
            info = matches[normalized]
            with archive.open(info, "r") as source:
                results.append(install_package_member(
                    root, str(package_path), normalized, source,
                    overwrite=overwrite,
                    project_path=package_member_project_path(
                        package_path, normalized)))
    return results
