"""Conservative semantic views for BigWorld model DataSections.

This module labels known resource fields but never rewrites or guesses the
PackedSection wire representation. Unknown and opaque payloads stay untouched.
"""
from __future__ import annotations

import base64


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
