"""Shared adapter helpers for extension-specific PackedSection Workers."""
from __future__ import annotations
import base64
import struct
from .PackedSection_codec import PackedSectionCodec, PackedSectionDocument


def scalar_document_value(type_id, raw):
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    value = text.replace("\\", "\\\\").replace("\r", "\\r").replace("\n", "\\n").replace("\t", "\\t")
    kind = "unknown"
    if type_id == 1:
        kind = "string"
    elif type_id == 2 and len(raw) in (0, 1, 2, 4, 8):
        kind = "int"
        fmt = {1: "<b", 2: "<h", 4: "<i", 8: "<q"}.get(len(raw))
        value = "0" if not raw else str(struct.unpack(fmt, raw)[0])
    elif type_id == 3 and len(raw) in (4, 8, 12, 16, 48):
        kind = "float"
        value = " ".join("%.9g" % item for item in struct.unpack(
            "<" + "f" * (len(raw) // 4), raw))
    elif type_id == 4 and len(raw) in (0, 1):
        kind = "bool"
        value = "true" if raw else "false"
    elif type_id in (5, 6):
        kind = "blob" if type_id == 5 else "encrypted_blob"
        value = base64.b64encode(raw).decode("ascii")
    return {
        "type": kind, "type_id": int(type_id), "value": value,
        "value_display": value, "original_value": value,
        "raw_base64": base64.b64encode(raw).decode("ascii"),
    }


def to_legacy_typed_document(data, extension, codec=None):
    codec = codec or PackedSectionCodec()
    packed = codec.decode(data)
    names = packed.string_table

    def convert(node, name="root"):
        raw = node.raw_data
        if node.node_kind == "value":
            result = {"name": name, "node_kind": "value"}
            result.update(scalar_document_value(node.data_type, raw))
            return result
        result = {
            "name": name, "node_kind": "section", "type": "section",
            "type_id": 0, "children": [],
        }
        if node.data_type != 0 or raw:
            result["self_value"] = scalar_document_value(node.data_type, raw)
        for child in node.children:
            result["children"].append(convert(child, names[child.name_index]))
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


def encode_legacy_typed_document(document, codec=None):
    metadata = document.get("packed_section_metadata")
    if metadata is None:
        raise ValueError("This legacy sidecar has no raw PackedSection metadata")
    packed = PackedSectionDocument.from_dict(metadata)
    return (codec or PackedSectionCodec()).encode(packed, mode="preserve")
