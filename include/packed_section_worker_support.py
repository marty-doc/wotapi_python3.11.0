"""Shared adapter helpers for extension-specific PackedSection Workers."""
from __future__ import annotations
import base64
import struct
from .PackedSection_codec import (
    PackedSectionCodec, PackedSectionDocument, PackedNode,
    WOT_CLIENT_PROFILE, WOT_U16_COMPAT_PROFILE,
    LEGACY_IH_COMPAT_PROFILE, scalar_to_text,
)


def scalar_document_value(type_id, raw):
    raw = bytes(raw)
    kind = "unknown"
    value = None
    if type_id == 1:
        kind = "string"
    elif type_id == 2 and len(raw) in (0, 1, 2, 4, 8):
        kind = "int"
    elif type_id == 3 and len(raw) in (0, 4, 8, 12, 16, 48):
        kind = "float"
    elif type_id == 4:
        kind = "bool"
    elif type_id in (5, 6):
        kind = "blob" if type_id == 5 else "encrypted_blob"
    if kind != "unknown":
        value = scalar_to_text(type_id, raw)
    else:
        value = base64.b64encode(raw).decode("ascii")
    result = {
        "type": kind, "type_id": int(type_id), "value": value,
        "value_display": value, "original_value": value,
        "raw_base64": base64.b64encode(raw).decode("ascii"),
    }
    if type_id == 3 and len(raw) == 48:
        values = struct.unpack("<12f", raw)
        rows = [
            list(values[index * 3:index * 3 + 3])
            for index in range(4)
        ]
        result["matrix34_rows"] = rows
        result["original_matrix34_rows"] = [
            list(row) for row in rows
        ]
    return result


def decode_packed_section(data, codec=None):
    """Decode WoT wire data first, then the explicit legacy IH variant."""
    codec = codec or PackedSectionCodec()
    try:
        return codec.decode(data, profile=WOT_CLIENT_PROFILE)
    except ValueError as wot_error:
        try:
            return codec.decode(data, profile=WOT_U16_COMPAT_PROFILE)
        except ValueError:
            try:
                return codec.decode(data, profile=LEGACY_IH_COMPAT_PROFILE)
            except ValueError:
                raise wot_error


def to_legacy_typed_document(data, extension, codec=None):
    packed = decode_packed_section(data, codec)
    names = packed.string_table

    def convert(node, name="root", name_index=None):
        raw = node.raw_data
        if node.node_kind == "value":
            result = {"name": name, "name_index": name_index, "node_kind": "value"}
            result.update(scalar_document_value(node.data_type, raw))
            return result
        result = {
            "name": name, "name_index": name_index,
            "node_kind": "section", "type": "section",
            "type_id": 0, "children": [],
        }
        if node.data_type != 0 or raw:
            result["self_value"] = scalar_document_value(node.data_type, raw)
        for child in node.children:
            result["children"].append(convert(
                child, names[child.name_index], child.name_index))
        return result

    return {
        "format": "BigWorldPackedSection",
        "format_version": packed.version,
        "magic": "0x62A14E45",
        "record_layout": packed.record_layout,
        "resource_extension": extension,
        "source_size": len(data),
        "root": convert(packed.root),
        "packed_section_metadata": packed.to_dict(),
    }


def _typed_scalar_bytes(item):
    kind = item.get("type", "unknown")
    type_id = int(item.get("type_id", -1))
    value = str(item.get("value", ""))
    matrix_rows = item.get("matrix34_rows")
    original_matrix_rows = item.get("original_matrix34_rows")
    matrix_edited = (
        matrix_rows is not None and matrix_rows != original_matrix_rows)
    if (item.get("original_value") is not None
            and value == item.get("original_value")
            and not matrix_edited):
        try:
            return type_id, base64.b64decode(
                item.get("raw_base64", "").encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid original scalar bytes: %s" % exc)
    if matrix_edited:
        if type_id != 3 or not isinstance(matrix_rows, (list, tuple)):
            raise ValueError("Matrix34 rows are valid only for FLOAT type 3")
        if len(matrix_rows) != 4 or any(
                not isinstance(row, (list, tuple)) or len(row) != 3
                for row in matrix_rows):
            raise ValueError("Matrix34 must contain exactly four rows of three floats")
        try:
            values = [float(value) for row in matrix_rows for value in row]
            return 3, struct.pack("<12f", *values)
        except (TypeError, ValueError, OverflowError, struct.error) as exc:
            raise ValueError("Invalid Matrix34 values: %s" % exc)
    if kind == "string" or type_id == 1:
        output, index = [], 0
        escapes = {"r": "\r", "n": "\n", "t": "\t", "\\": "\\"}
        while index < len(value):
            if value[index] == "\\" and index + 1 < len(value) and value[index + 1] in escapes:
                output.append(escapes[value[index + 1]])
                index += 2
            else:
                output.append(value[index])
                index += 1
        return 1, "".join(output).encode("utf-8")
    if kind == "int" or type_id == 2:
        number = int(value)
        if number == 0:
            return 2, b""
        for fmt, low, high in (
            ("<b", -128, 127), ("<h", -32768, 32767),
            ("<i", -2147483648, 2147483647),
            ("<q", -(1 << 63), (1 << 63) - 1),
        ):
            if low <= number <= high:
                return 2, struct.pack(fmt, number)
        raise ValueError("Integer is outside signed 64-bit range")
    if kind == "float" or type_id == 3:
        values = [float(part) for part in value.split()]
        if len(values) not in (1, 2, 3, 4, 12):
            raise ValueError("Float payload must contain 1, 2, 3, 4, or 12 values")
        return 3, struct.pack("<" + "f" * len(values), *values)
    if kind == "bool" or type_id == 4:
        normalized = value.lower()
        if normalized not in ("true", "false", "1", "0"):
            raise ValueError("Boolean must be true or false")
        # BigWorld asBool uses ownDataLen > 0; false is therefore empty.
        return 4, b"\x01" if normalized in ("true", "1") else b""
    if kind == "blob" or type_id == 5:
        try:
            return 5, base64.b64decode(value.encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid blob base64: %s" % exc)
    if kind == "encrypted_blob" or type_id == 6:
        raise ValueError("Encrypted blobs cannot be edited without an explicit key")
    raise ValueError("Unknown scalar values must remain byte-for-byte unchanged")


def encode_legacy_typed_document(document, codec=None):
    """Convert the editable legacy view back to the generic codec tree."""
    metadata = document.get("packed_section_metadata")
    if metadata is None:
        raise ValueError("This sidecar has no raw PackedSection metadata")
    version = metadata.get("version", 0)
    layout = metadata.get("record_layout", "HI")
    names = list(metadata.get("string_table", []))
    try:
        trailing = base64.b64decode(
            metadata.get("trailing_b64", "").encode("ascii"), validate=True)
    except (ValueError, UnicodeEncodeError) as exc:
        raise ValueError("Invalid trailing bytes metadata: %s" % exc)

    def resolve_name_index(item, root=False):
        name = item.get("name")
        name_index = item.get("name_index")
        if root:
            return None
        if not isinstance(name, str) or not name or "\x00" in name:
            raise ValueError("Every non-root typed node needs a valid name")
        if (not isinstance(name_index, int) or isinstance(name_index, bool)
                or name_index < 0 or name_index > 65535):
            name_index = None
        if name_index is None or name_index >= len(names) or names[name_index] != name:
            try:
                name_index = names.index(name)
            except ValueError:
                name_index = len(names)
                if name_index > 65535:
                    raise ValueError("PackedSection string table exceeds uint16 indices")
                names.append(name)
            item["name_index"] = name_index
        return name_index

    def build(item, root=False):
        kind = item.get("node_kind", "section")
        name = item.get("name")
        name_index = resolve_name_index(item, root=root)
        if kind == "value":
            data_type, raw = _typed_scalar_bytes(item)
            if data_type == 0:
                raise ValueError("A scalar child cannot have DATA_SECTION type")
            return PackedNode(name=name, name_index=name_index,
                              node_kind="value", data_type=data_type,
                              raw_data=raw)
        if kind != "section":
            raise ValueError("Invalid typed node kind")
        own = item.get("self_value")
        if own is None:
            own_type, own_raw = 0, b""
        else:
            own_type, own_raw = _typed_scalar_bytes(own)
        children = [build(child) for child in item.get("children", [])]
        return PackedNode(name=name, name_index=name_index,
                          node_kind="section", data_type=own_type,
                          raw_data=own_raw, children=children)

    root = build(document.get("root", {}), True)
    packed = PackedSectionDocument(
        version=version, string_table=names, root=root,
        record_layout=layout, trailing_data=trailing,
        profile_name=metadata.get("profile"))
    return (codec or PackedSectionCodec()).encode(packed, mode="preserve")
