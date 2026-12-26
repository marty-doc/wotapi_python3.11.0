"""BigWorld .model resource Worker.

The extension selects model-specific presentation only. Actual encoding is
detected from the resource bytes, so XML models and PackedSection models are
handled separately.
"""
from __future__ import annotations
import base64
import xml.etree.ElementTree as ET
from .PackedSection_codec import PackedSectionCodec
from .PackedSection_codec import to_legacy_typed_document, encode_legacy_typed_document
from .xml_worker import XMLWorker


class ModelWorker:
    extension = ".model"

    def __init__(self, codec=None):
        self.codec = codec or PackedSectionCodec()
        self.xml_worker = XMLWorker(self.codec)

    def detect(self, data):
        raw = bytes(data)
        if self.codec.detect(raw):
            return "packed_section"
        probe = raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw
        if probe.lstrip(b" \t\r\n").startswith(b"<"):
            return "xml"
        return None

    def decode(self, data):
        raw = bytes(data)
        kind = self.detect(raw)
        if kind == "packed_section":
            document = to_legacy_typed_document(
                raw, self.extension, self.codec)
            document["semantic"] = analyze_model_document(document)
            # Keep the typed sidecar lossless, and expose a readable DataSection
            # XML projection for inspection. XML is never used for byte-exact
            # rebuilding; encode() continues to use the typed raw metadata.
            try:
                projection = self.xml_worker.decode(raw, root_name="model")
                document["readable_format"] = "xml"
                document["readable_text"] = projection["text"]
            except (ValueError, UnicodeError) as exc:
                # A valid binary tree may contain names that XML cannot
                # represent. Keep its lossless typed view available.
                document["readable_format"] = None
                document["readable_text"] = None
                document["readable_error"] = "%s: %s" % (
                    type(exc).__name__, exc)
            return document
        if kind == "xml":
            parsed = self.xml_worker.decode(raw, root_name="model")
            return {
                "format": "BigWorldModelXML",
                "resource_extension": self.extension,
                "text": parsed["text"],
                "original_text": parsed["text"],
                "source_text": parsed.get("source_text"),
                "encoding": parsed.get("encoding", "utf-8"),
                "had_utf8_bom": parsed.get("had_utf8_bom", False),
                "raw_base64": base64.b64encode(raw).decode("ascii"),
                "source_size": len(raw),
                "xml_valid": True,
            }
        raise ValueError(".model content is neither XML nor PackedSection")

    def encode(self, document):
        if document.get("format") == "BigWorldPackedSection":
            if document.get("resource_extension") != self.extension:
                raise ValueError("PackedSection sidecar belongs to another resource extension")
            return encode_legacy_typed_document(document, self.codec)
        if document.get("format") == "BigWorldModelXML":
            text = document.get("text")
            if text == document.get("original_text") and document.get("raw_base64"):
                return base64.b64decode(document["raw_base64"].encode("ascii"), validate=True)
            if not isinstance(text, str):
                raise ValueError("Model XML text must be a string")
            ET.fromstring(text)
            payload = text.encode("utf-8")
            if document.get("had_utf8_bom"):
                payload = b"\xef\xbb\xbf" + payload
            return payload
        raise ValueError("Unsupported .model worker document")

    def validate(self, data):
        try:
            self.decode(data)
            return {"valid": True, "error": None}
        except Exception as exc:
            return {"valid": False, "error": "%s: %s" % (type(exc).__name__, exc)}


# Conservative semantic projections for model-related DataSections.
def _children(node):
    return node.get("children", []) if isinstance(node, dict) else []


def _named(node, name):
    return [child for child in _children(node) if child.get("name") == name]


def _one(node, name):
    matches = _named(node, name)
    return matches[0] if matches else None


def _walk(node, path=()):
    for child in _children(node):
        child_path = path + (child.get("name", ""),)
        yield child_path, child
        yield from _walk(child, child_path)


def _find_all(node, name):
    return [(path, item) for path, item in _walk(node)
            if item.get("name") == name]


def _raw_size(node):
    encoded = node.get("raw_base64", "") if isinstance(node, dict) else ""
    try:
        return len(base64.b64decode(encoded.encode("ascii"), validate=True))
    except (ValueError, UnicodeEncodeError, AttributeError):
        return None


def _scalar(node):
    if not isinstance(node, dict) or node.get("node_kind") != "value":
        return None
    return {
        "type": node.get("type"),
        "type_id": node.get("type_id"),
        "value": node.get("value_display", node.get("value")),
        "byte_length": _raw_size(node),
    }


def _vector3(node):
    if not isinstance(node, dict):
        return None
    rows = node.get("matrix34_rows")
    if rows is not None:
        return None
    scalar = _scalar(node)
    if not scalar:
        return None
    text = scalar.get("value")
    if not isinstance(text, str):
        return None
    try:
        values = [float(part) for part in text.split()]
    except ValueError:
        return None
    return values if len(values) == 3 else None


def _matrix34(node):
    rows = node.get("matrix34_rows") if isinstance(node, dict) else None
    if not isinstance(rows, list) or len(rows) != 4:
        return None
    if any(not isinstance(row, list) or len(row) != 3 for row in rows):
        return None
    return rows


def _bounds(node):
    if not isinstance(node, dict):
        return None
    minimum = _one(node, "min")
    maximum = _one(node, "max")
    return {
        "min": _vector3(minimum),
        "max": _vector3(maximum),
        "complete": _vector3(minimum) is not None and _vector3(maximum) is not None,
    }


def _field(node, name, role):
    matches = _named(node, name)
    if not matches:
        return None
    values = []
    for item in matches:
        value = _scalar(item)
        if value is None:
            value = {"kind": "section", "child_count": len(_children(item))}
        values.append(value)
    return {"role": role, "occurrences": values}


def _opaque_payload(node):
    result = _scalar(node)
    if result is None:
        return None
    if result.get("type") in ("blob", "encrypted_blob", "unknown"):
        result["opaque"] = True
    return result


def analyze_model_document(document):
    """Return a conservative semantic index for a .model typed sidecar."""
    root = document.get("root", {})
    visual = _field(root, "nodelessVisual", "visual_resource_reference")
    bounds_node = _one(root, "visibilityBox")
    result = {
        "schema": "bigworld_model",
        "interpretation": "field-name based; original typed tree remains authoritative",
        "visual_reference": None,
        "visibility_box": None,
        "recognized_fields": [],
    }
    if visual:
        result["recognized_fields"].append("nodelessVisual")
        occurrence = visual["occurrences"][0]
        result["visual_reference"] = occurrence.get("value")
    if bounds_node is not None:
        result["recognized_fields"].append("visibilityBox")
        result["visibility_box"] = _bounds(bounds_node)
    return result


def analyze_visual_processed_document(document):
    """Return a conservative semantic index for a .visual_processed sidecar."""
    root = document.get("root", {})
    result = {
        "schema": "bigworld_visual_processed",
        "interpretation": (
            "field-name based; binary geometry payloads are not decoded "
            "without a verified vertex/index layout"
        ),
        "bounding_box": None,
        "transform": None,
        "geometry": [],
        "render_sets": [],
        "materials": [],
        "field_values": [],
        "recognized_fields": [],
    }

    bounds_node = _one(root, "boundingBox")
    if bounds_node is not None:
        result["bounding_box"] = _bounds(bounds_node)
        result["recognized_fields"].append("boundingBox")

    transforms = _find_all(root, "transform")
    if transforms:
        result["transform"] = [
            {"path": list(path), "matrix34": _matrix34(item)}
            for path, item in transforms
        ]
        result["recognized_fields"].append("transform")

    for name, destination in (
            ("geometry", "geometry"), ("renderSet", "render_sets"),
            ("material", "materials")):
        for path, item in _find_all(root, name):
            summary = {"path": list(path),
                       "child_count": len(_children(item))}
            for child_name in ("geometrySize", "groupOrigin", "identifier",
                               "materialKind", "node", "primitive",
                               "vertices", "indices", "fx", "Texture",
                               "texture", "property"):
                child = _one(item, child_name)
                if child is None:
                    continue
                scalar = _opaque_payload(child)
                if scalar is not None:
                    summary[child_name] = scalar
                else:
                    summary[child_name] = {
                        "kind": "section",
                        "child_count": len(_children(child)),
                    }
            result[destination].append(summary)
            result["recognized_fields"].append(name)

    # Index important values wherever they occur, retaining their full paths.
    for name in ("vertices", "indices", "groupOrigin", "geometrySize",
                 "collisionFlags", "treatAsWorldSpaceObject", "Texture",
                 "texture", "materialKind", "identifier", "primitive", "fx"):
        for path, item in _find_all(root, name):
            value = _opaque_payload(item)
            if value is None:
                value = {"kind": "section",
                         "child_count": len(_children(item))}
            result["field_values"].append({
                "name": name, "path": list(path), "data": value,
            })
            result["recognized_fields"].append(name)

    result["recognized_fields"] = list(dict.fromkeys(
        result["recognized_fields"]))
    return result


__all__ = [
    "ModelWorker", "analyze_model_document",
    "analyze_visual_processed_document",
]
