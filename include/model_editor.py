"""Standalone WoT model editor for linked .model, .visual_processed and
.primitives_processed resources.

The three source files remain independent typed documents. The module also
supports a dedicated GUI process launched directly by the main application.
"""
from __future__ import annotations

# Support both package imports (from main application/tests) and direct launch:
# python include/model_editor.py --res-root <project-res-directory>
if __package__ in (None, ""):
    import sys as _sys
    from pathlib import Path as _BootstrapPath

    _project_root = _BootstrapPath(__file__).resolve().parent.parent
    if str(_project_root) not in _sys.path:
        _sys.path.insert(0, str(_project_root))
    __package__ = "include"


import hashlib
import json
import math
import os
import shutil
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .model_worker import ModelWorker
from .visual_processed_worker import VisualProcessedWorker
from .havok_worker import HavokWorker
from .primitives_processed_worker import (
    decode_file as decode_primitives_file,
    encode_document as encode_primitives_document,
    validate_document as validate_primitives_document,
)


def _sub(a, b):
    return [a[index] - b[index] for index in range(3)]


def _dot(a, b):
    return sum(a[index] * b[index] for index in range(3))


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _normalise(value):
    length = math.sqrt(_dot(value, value))
    if length <= 1e-12:
        return [0.0, 0.0, 1.0]
    return [component / length for component in value]


def _json_safe(value):
    if isinstance(value, ET.Element):
        return {
            "tag": value.tag,
            "attributes": dict(value.attrib),
            "text": value.text,
            "children": [_json_safe(child) for child in list(value)],
        }
    if isinstance(value, Path):
        return value.as_posix()
    if isinstance(value, bytes):
        return {"bytes_hex": value.hex()}
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if isinstance(value, float) and not math.isfinite(value):
        return repr(value)
    return value


def _children(node):
    if isinstance(node, dict):
        return node.get("children", [])
    if isinstance(node, ET.Element):
        return list(node)
    return []


def _name(node):
    return node.get("name", "") if isinstance(node, dict) else node.tag


def _value(node):
    if isinstance(node, dict):
        if node.get("node_kind") != "value":
            return None
        return node.get("value_display", node.get("value"))
    if isinstance(node, ET.Element):
        return node.text.strip() if node.text else ""
    return None


def _named(node, name):
    return [item for item in _children(node) if _name(item) == name]


def _one(node, name):
    matches = _named(node, name)
    return matches[0] if matches else None


def _walk(node, path=()):
    for child in _children(node):
        child_path = path + (_name(child),)
        yield child_path, child
        yield from _walk(child, child_path)


def _typed_root(document, expected_xml_format):
    if document.get("format") == "BigWorldPackedSection":
        return document.get("root", {})
    if document.get("format") == expected_xml_format:
        return ET.fromstring(document.get("text", ""))
    raise ValueError("Unsupported resource document format: %s" %
                     document.get("format"))


def _set_scalar(node, value):
    if isinstance(node, dict):
        if node.get("node_kind") != "value":
            raise ValueError("Expected a typed scalar node")
        text = str(value)
        node["value"] = text
        node["value_display"] = text
        return
    if isinstance(node, ET.Element):
        node.text = str(value)
        return
    raise ValueError("Unsupported scalar node")


def _sync_xml_document(document, root):
    if isinstance(root, ET.Element):
        document["text"] = ET.tostring(root, encoding="unicode")


def _format_vector(values):
    return " ".join("%.9g" % float(value) for value in values)


def _bounds_from_positions(positions):
    if not positions:
        return None
    return {
        "min": [min(float(p[i]) for p in positions) for i in range(3)],
        "max": [max(float(p[i]) for p in positions) for i in range(3)],
    }


def _extract_bounds(root, field_name):
    box = _one(root, field_name)
    if box is None:
        return None
    minimum = _one(box, "min")
    maximum = _one(box, "max")
    if minimum is None or maximum is None:
        return None
    try:
        low = [float(x) for x in str(_value(minimum)).split()]
        high = [float(x) for x in str(_value(maximum)).split()]
        if len(low) == 3 and len(high) == 3:
            return {"min": low, "max": high}
    except (TypeError, ValueError):
        pass
    return None


def _update_bounds(root, field_name, bounds):
    box = _one(root, field_name)
    if box is None or not bounds:
        return False
    minimum = _one(box, "min")
    maximum = _one(box, "max")
    if minimum is None or maximum is None:
        return False
    _set_scalar(minimum, _format_vector(bounds["min"]))
    _set_scalar(maximum, _format_vector(bounds["max"]))
    return True


def _normalise_resource_reference(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Empty model resource reference")
    value = value.strip().replace("\\", "/")
    while value.startswith("/"):
        value = value[1:]
    if value.lower().startswith("res/"):
        value = value[4:]
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError("Unsafe model resource reference: %s" % value)
    if path.parts and ":" in path.parts[0]:
        raise ValueError("Drive-qualified model resource reference is not allowed")
    return path.as_posix()


def _inside(root: Path, path: Path) -> bool:
    root = root.resolve()
    path = path.resolve()
    return path == root or root in path.parents


def _resolve_file(res_root: Path, reference: str, extensions):
    relative = _normalise_resource_reference(reference)
    base = res_root.joinpath(*PurePosixPath(relative).parts)
    candidates = []
    if base.suffix:
        candidates.append(base)
    else:
        candidates.extend(base.with_suffix(extension) for extension in extensions)
    for candidate in candidates:
        if _inside(res_root, candidate) and candidate.is_file():
            return candidate
    raise FileNotFoundError(
        "Could not resolve resource %r under %s (tried %s)" %
        (reference, res_root, ", ".join(str(x) for x in candidates)))


def _model_visual_references(document):
    root = _typed_root(document, "BigWorldModelXML")
    references = []
    for name in ("nodefullVisual", "nodelessVisual"):
        for node in _named(root, name):
            value = _value(node)
            if isinstance(value, str) and value.strip():
                references.append({"kind": name, "path": value.strip()})
    # A few client branches place visual references under a nested section.
    if not references:
        for path, node in _walk(root):
            if path and path[-1] in ("nodefullVisual", "nodelessVisual"):
                value = _value(node)
                if isinstance(value, str) and value.strip():
                    references.append({"kind": path[-1], "path": value.strip()})
    unique = []
    seen = set()
    for item in references:
        key = (item["kind"], item["path"].replace("\\", "/").casefold())
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def _matrix34(node):
    if isinstance(node, ET.Element):
        try:
            values = [float(part) for part in (node.text or "").split()]
        except ValueError:
            return None
        if len(values) == 12:
            return [values[index:index + 3] for index in range(0, 12, 3)]
        return None
    if not isinstance(node, dict):
        return None
    matrix = node.get("matrix34_rows")
    if matrix is None:
        matrix = (node.get("self_value") or {}).get("matrix34_rows")
    if isinstance(matrix, list) and len(matrix) == 4:
        if all(isinstance(row, list) and len(row) == 3 for row in matrix):
            return matrix
    rows = []
    for index in range(4):
        row = _one(node, "row%d" % index)
        value = _value(row) if row is not None else None
        try:
            values = [float(part) for part in str(value).split()]
        except (TypeError, ValueError):
            return None
        if len(values) != 3:
            return None
        rows.append(values)
    return rows if len(rows) == 4 else None


def _model_parent_reference(document):
    root = _typed_root(document, "BigWorldModelXML")
    value = _value(_one(root, "parent"))
    return value.strip() if isinstance(value, str) and value.strip() else None


def _identity_matrix34():
    return [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
        [0.0, 0.0, 0.0],
    ]


def _compose_matrix34(local, parent):
    # BigWorld Matrix34 stores translation in row 3 and uses row vectors.
    result = [[0.0, 0.0, 0.0] for _ in range(4)]
    for row in range(3):
        for column in range(3):
            result[row][column] = sum(
                local[row][axis] * parent[axis][column]
                for axis in range(3))
    for column in range(3):
        result[3][column] = (
            sum(local[3][axis] * parent[axis][column]
                for axis in range(3)) + parent[3][column])
    return result


def _transform_position(matrix, position):
    if not matrix:
        return [float(value) for value in position]
    x, y, z = [float(value) for value in position]
    return [
        x * matrix[0][0] + y * matrix[1][0] + z * matrix[2][0] + matrix[3][0],
        x * matrix[0][1] + y * matrix[1][1] + z * matrix[2][1] + matrix[3][1],
        x * matrix[0][2] + y * matrix[1][2] + z * matrix[2][2] + matrix[3][2],
    ]


def _node_transforms(root):
    nodes = {}

    def visit(node, inherited_parent=None):
        current_parent = inherited_parent
        if _name(node) == "node":
            identifier = _value(_one(node, "identifier"))
            transform = _one(node, "transform")
            local_matrix = _matrix34(transform) if transform is not None else None
            parent_reference = _value(_one(node, "parent"))
            parent = (parent_reference.strip()
                      if isinstance(parent_reference, str) and parent_reference.strip()
                      else inherited_parent)
            if isinstance(identifier, str) and identifier:
                nodes[identifier] = {
                    "parent": parent,
                    "local": local_matrix or _identity_matrix34(),
                }
                current_parent = identifier
        for child in _children(node):
            visit(child, current_parent)

    visit(root)
    resolved = {}
    resolving = set()

    def resolve(identifier):
        if identifier in resolved:
            return resolved[identifier]
        if identifier in resolving:
            return nodes[identifier]["local"]
        resolving.add(identifier)
        item = nodes[identifier]
        parent = item["parent"]
        local = item["local"]
        if parent in nodes:
            world = _compose_matrix34(local, resolve(parent))
        else:
            world = local
        resolving.remove(identifier)
        resolved[identifier] = world
        return world

    for identifier in nodes:
        resolve(identifier)
    return resolved


def _material_data(primitive_group_node):
    material = _one(primitive_group_node, "material")
    if material is None:
        return {}
    result = {}
    for name in (
            "identifier", "fx", "collisionFlags", "materialKind",
            "castsShadow", "doubleSided", "alphaReference",
            "alphaTestEnable"):
        value = _value(_one(material, name))
        if value is not None:
            result[name] = value
    properties = []
    for prop in _named(material, "property"):
        self_value = prop.get("self_value", {}) if isinstance(prop, dict) else {}
        property_name = self_value.get("value_display", self_value.get("value"))
        item = {"name": property_name}
        for child in _children(prop):
            item["type"] = _name(child)
            item["value"] = _value(child)
        properties.append(item)
    if properties:
        result["properties"] = properties
    return result


def _apply_quantized_position_scale(primitive_document, visual_bounds):
    """Turn set3 normalized int16 positions into model-space coordinates."""
    section_map = {
        section.get("name"): section
        for section in primitive_document.get("sections", [])
    }
    if not visual_bounds:
        quantized = [
            section.get("name") for section in primitive_document.get("sections", [])
            if (section.get("decoded", {}).get("layout", {}).get("position_encoding")
                == "visual_bbox_snorm16")
        ]
        if quantized:
            raise ValueError(
                "set3 quantized vertices require visual_processed boundingBox: %s" %
                ", ".join(quantized))
        return
    scale = [
        max(abs(float(visual_bounds["min"][axis])),
            abs(float(visual_bounds["max"][axis]))) or 1.0
        for axis in range(3)
    ]
    for section in primitive_document.get("sections", []):
        decoded = section.get("decoded", {})
        layout = decoded.get("layout", {})
        if layout.get("position_encoding") != "visual_bbox_snorm16":
            continue
        decoded["position_scale"] = list(scale)
        for record in decoded.get("records", []):
            quantized = record.get("position_quantized")
            if quantized and len(quantized) == 3:
                record["position"] = [
                    int(quantized[axis]) / 32767.0 * scale[axis]
                    for axis in range(3)
                ]


def _primitive_section_map(document):
    return {section.get("name"): section
            for section in document.get("sections", [])}


def _section_base(reference, suffix):
    if not isinstance(reference, str):
        return None
    value = reference.strip().replace("\\", "/")
    if value.lower().endswith(suffix):
        return value[:-len(suffix)]
    return None


def _match_primitive_group(primitive_document, vertices_ref, primitive_ref):
    groups = primitive_document.get("primitive_groups", [])
    vbase = _section_base(vertices_ref, ".vertices")
    ibase = _section_base(primitive_ref, ".indices")
    if vbase is None and vertices_ref in ("vertices", "vertex"):
        vbase = ""
    if ibase is None and primitive_ref in ("indices", "index"):
        ibase = ""
    if vbase is not None and ibase is not None and vbase.casefold() == ibase.casefold():
        for group in groups:
            if group.get("name", "").casefold() == vbase.casefold():
                return group
    if len([group for group in groups if group.get("complete")]) == 1:
        return next(group for group in groups if group.get("complete"))
    # Exact section-name matches are useful when the visual stores the full
    # names rather than the common bare "vertices"/"indices" identifiers.
    section_names = {item.get("name") for item in primitive_document.get("sections", [])}
    if vertices_ref in section_names and primitive_ref in section_names:
        for group in groups:
            mapping = group.get("sections", {})
            if (mapping.get("vertices") == vertices_ref and
                    mapping.get("indices") == primitive_ref):
                return group
    return None


def _obj_index(value, count):
    index = int(value)
    if index == 0:
        raise ValueError("OBJ indices are one-based; zero is invalid")
    resolved = index - 1 if index > 0 else count + index
    if resolved < 0 or resolved >= count:
        raise ValueError("OBJ index is outside its source array")
    return resolved


def _compute_tangent_space(positions, normals, uvs, indices):
    tangent_acc = [[0.0, 0.0, 0.0] for _ in positions]
    bitangent_acc = [[0.0, 0.0, 0.0] for _ in positions]
    for offset in range(0, len(indices), 3):
        i0, i1, i2 = indices[offset:offset + 3]
        p0, p1, p2 = positions[i0], positions[i1], positions[i2]
        uv0, uv1, uv2 = uvs[i0], uvs[i1], uvs[i2]
        edge1, edge2 = _sub(p1, p0), _sub(p2, p0)
        du1, dv1 = uv1[0] - uv0[0], uv1[1] - uv0[1]
        du2, dv2 = uv2[0] - uv0[0], uv2[1] - uv0[1]
        determinant = du1 * dv2 - du2 * dv1
        if abs(determinant) <= 1e-10:
            continue
        inverse = 1.0 / determinant
        tangent = [
            (edge1[i] * dv2 - edge2[i] * dv1) * inverse
            for i in range(3)
        ]
        bitangent = [
            (edge2[i] * du1 - edge1[i] * du2) * inverse
            for i in range(3)
        ]
        for index in (i0, i1, i2):
            for axis in range(3):
                tangent_acc[index][axis] += tangent[axis]
                bitangent_acc[index][axis] += bitangent[axis]

    tangents, binormals = [], []
    for index, normal in enumerate(normals):
        normal = _normalise(normal)
        tangent = tangent_acc[index]
        projection = _dot(normal, tangent)
        tangent = [tangent[i] - normal[i] * projection for i in range(3)]
        if _dot(tangent, tangent) <= 1e-12:
            fallback = [1.0, 0.0, 0.0] if abs(normal[0]) < 0.9 else [0.0, 1.0, 0.0]
            tangent = _cross(fallback, normal)
        tangent = _normalise(tangent)
        bitangent = _normalise(_cross(normal, tangent))
        if _dot(bitangent, bitangent_acc[index]) < 0.0:
            bitangent = [-component for component in bitangent]
        tangents.append(tangent)
        binormals.append(bitangent)
    return tangents, binormals


class ModelResourceSet:
    """Load, link, validate and save one local WoT three-resource model set."""

    def __init__(self, model_path, res_root=None):
        self.model_path = Path(model_path).resolve()
        if not self.model_path.is_file():
            raise FileNotFoundError(str(self.model_path))
        if res_root is None:
            parent = self.model_path.parent
            candidates = [p for p in (self.model_path.parent, *self.model_path.parents)
                          if p.name.casefold() == "res"]
            res_root = candidates[0] if candidates else parent
        self.res_root = Path(res_root).resolve()
        if not _inside(self.res_root, self.model_path):
            raise ValueError("Model file must be inside the project-local res workspace")
        self.model_worker = ModelWorker()
        self.visual_worker = VisualProcessedWorker()
        self.havok_worker = HavokWorker()
        self.havok_resources = []
        self.model_document = None
        self.model_resources = []
        self.visual_resources = []
        self.primitive_resources = []
        self.meshes = []
        self.node_transforms = {}
        self.bounds = None
        self.diagnostics = []
        self.load()

    def load(self):
        self.model_document = None
        self.model_resources = []
        self.visual_resources = []
        self.primitive_resources = []
        self.havok_resources = []
        self.meshes = []
        self.node_transforms = {}
        self.diagnostics = []

        pending_models = [self.model_path]
        seen_models = set()
        seen_visuals = set()
        seen_primitives = set()

        while pending_models:
            current_model_path = pending_models.pop(0).resolve()
            if current_model_path in seen_models:
                self.diagnostics.append(
                    "Repeated or cyclic .model parent reference: %s" %
                    current_model_path)
                continue
            if not _inside(self.res_root, current_model_path):
                raise ValueError("Model parent escaped project res workspace")
            seen_models.add(current_model_path)
            if not current_model_path.is_file():
                self.diagnostics.append(
                    "Referenced parent .model is missing: %s" % current_model_path)
                continue

            model_document = self.model_worker.decode(
                current_model_path.read_bytes())
            model_root = _typed_root(model_document, "BigWorldModelXML")
            model_record = {
                "path": current_model_path,
                "document": model_document,
                "root": model_root,
                "parent": _model_parent_reference(model_document),
                "extent": _value(_one(model_root, "extent")),
                "visual_paths": [],
            }
            self.model_resources.append(model_record)
            if self.model_document is None:
                self.model_document = model_document

            parent_reference = model_record["parent"]
            if parent_reference:
                try:
                    parent_path = _resolve_file(
                        self.res_root, parent_reference, (".model",))
                    pending_models.append(parent_path)
                except (FileNotFoundError, ValueError) as exc:
                    self.diagnostics.append(
                        "Could not resolve parent model %r: %s" %
                        (parent_reference, exc))

            references = _model_visual_references(model_document)
            if not references:
                self.diagnostics.append(
                    "%s has no nodefullVisual/nodelessVisual reference" %
                    current_model_path.name)

            for reference in references:
                visual_path = _resolve_file(
                    self.res_root, reference["path"],
                    (".visual_processed", ".visual"))
                if visual_path.suffix.lower() != ".visual_processed":
                    self.diagnostics.append(
                        ("Legacy .visual reference is not handled by this loader: %s" %
                         visual_path))
                    continue

                model_record["visual_paths"].append(visual_path)
                if visual_path in seen_visuals:
                    for visual in self.visual_resources:
                        if visual["path"] == visual_path:
                            visual.setdefault("model_paths", []).append(
                                current_model_path)
                    continue
                seen_visuals.add(visual_path)

                visual_document = self.visual_worker.decode(
                    visual_path.read_bytes())
                primitive_path = visual_path.with_suffix(
                    ".primitives_processed")
                if (not _inside(self.res_root, primitive_path) or
                        not primitive_path.is_file()):
                    raise FileNotFoundError(
                        "Companion .primitives_processed not found for %s" %
                        visual_path)
                visual_root = _typed_root(
                    visual_document, "BigWorldVisualProcessedXML")
                primitive_document = decode_primitives_file(primitive_path)
                visual_bounds = _extract_bounds(visual_root, "boundingBox")
                _apply_quantized_position_scale(
                    primitive_document, visual_bounds)
                section_map = _primitive_section_map(primitive_document)
                transforms = _node_transforms(visual_root)
                self.node_transforms.update(transforms)

                visual_record = {
                    "reference": reference, "path": visual_path,
                    "document": visual_document, "root": visual_root,
                    "model_paths": [current_model_path],
                }
                self.visual_resources.append(visual_record)
                if primitive_path not in seen_primitives:
                    seen_primitives.add(primitive_path)
                    primitive_record = {
                        "path": primitive_path, "visual_path": visual_path,
                        "document": primitive_document,
                        "section_map": section_map,
                    }
                    self.primitive_resources.append(primitive_record)
                else:
                    primitive_record = next(
                        item for item in self.primitive_resources
                        if item["path"] == primitive_path)
                    primitive_document = primitive_record["document"]
                    section_map = primitive_record["section_map"]

                render_sets = [
                    node for _, node in _walk(visual_root)
                    if _name(node) == "renderSet"
                ]
                for render_index, render_set in enumerate(render_sets):
                    geometry = _one(render_set, "geometry")
                    if geometry is None:
                        self.diagnostics.append(
                            "%s renderSet[%d] has no geometry section" %
                            (visual_path.name, render_index))
                        continue
                    vertices_ref = _value(_one(geometry, "vertices"))
                    primitive_ref = _value(_one(geometry, "primitive"))
                    if not vertices_ref or not primitive_ref:
                        self.diagnostics.append(
                            "%s renderSet[%d] has incomplete geometry references" %
                            (visual_path.name, render_index))
                        continue
                    group = _match_primitive_group(
                        primitive_document, vertices_ref, primitive_ref)
                    if group is None:
                        self.diagnostics.append(
                            ("%s renderSet[%d] geometry refs %r / %r did not match a "
                             "primitive section pair" %
                             (visual_path.name, render_index,
                              vertices_ref, primitive_ref)))
                        continue
                    mapping = group["sections"]
                    vertex_section = section_map[mapping["vertices"]]
                    index_section = section_map[mapping["indices"]]
                    vertices = vertex_section.get("decoded", {})
                    indices = index_section.get("decoded", {})
                    if (vertices.get("status") != "decoded" or
                            indices.get("status") != "decoded"):
                        self.diagnostics.append(
                            "%s renderSet[%d] uses an unknown vertex/index layout" %
                            (visual_path.name, render_index))
                        continue
                    node_name = _value(_one(render_set, "node"))
                    material_nodes = _named(geometry, "primitiveGroup")
                    materials = [_material_data(node) for node in material_nodes]
                    uv2_values = None
                    colour_values = None
                    uv2_name = mapping.get("uv2")
                    colour_name = mapping.get("colour")
                    if uv2_name:
                        uv2_document = section_map[uv2_name].get("decoded", {})
                        if uv2_document.get("status") == "decoded":
                            if uv2_document.get("count") == vertices.get("count"):
                                uv2_values = uv2_document.get("values", [])
                            else:
                                self.diagnostics.append(
                                    "%s: UV2 stream count does not match vertices" %
                                    primitive_path.name)
                    if colour_name:
                        colour_document = section_map[colour_name].get("decoded", {})
                        if colour_document.get("status") == "decoded":
                            if colour_document.get("count") == vertices.get("count"):
                                colour_values = colour_document.get("values", [])
                            else:
                                self.diagnostics.append(
                                    "%s: colour stream count does not match vertices" %
                                    primitive_path.name)
                    submeshes = [
                        {
                            "group": group_data,
                            "material": materials[index] if index < len(materials) else None,
                        }
                        for index, group_data in enumerate(indices.get("groups", []))
                    ]
                    mesh = {
                        "id": "%s:%d:%s" % (
                            visual_path.as_posix(), render_index,
                            group.get("name", "")),
                        "name": group.get("name") or visual_path.stem,
                        "model_path": current_model_path,
                        "visual_path": visual_path,
                        "primitives_path": primitive_path,
                        "render_set_index": render_index,
                        "node": node_name,
                        "matrix34": transforms.get(node_name),
                        "vertices_ref": vertices_ref,
                        "primitive_ref": primitive_ref,
                        "vertex_format": vertices.get("format"),
                        "vertex_count": vertices.get("count", 0),
                        "records": vertices.get("records", []),
                        "positions": [
                            record["position"]
                            for record in vertices.get("records", [])
                        ],
                        "normals": [
                            record.get("normal")
                            for record in vertices.get("records", [])
                        ],
                        "uv0": [
                            record.get("uv0")
                            for record in vertices.get("records", [])
                        ],
                        "uv1": (
                            uv2_values if uv2_values is not None else
                            [record.get("uv1")
                             for record in vertices.get("records", [])]
                            if vertices.get("layout", {}).get("uv_sets") == 2
                            else None
                        ),
                        "colours": colour_values,
                        "indices": indices.get("indices", []),
                        "triangles": indices.get("triangles", []),
                        "primitive_groups": indices.get("groups", []),
                        "materials": materials,
                        "submeshes": submeshes,
                        "streams": [
                            _value(item) for item in _named(geometry, "stream")
                        ],
                        "source_group": group,
                        "vertex_section": vertex_section,
                        "index_section": index_section,
                        "visual_document": visual_document,
                        "primitive_document": primitive_document,
                    }
                    self.meshes.append(mesh)

        # Havok companions are discovered by the same-basename convention.
        # This is a useful association hint, not proof of an explicit engine
        # reference. The worker currently validates and preserves TAG0 bytes;
        # it does not rewrite collision data after visual geometry edits.
        seen_havok = set()
        for model in self.model_resources:
            havok_path = model["path"].with_suffix(".havok").resolve()
            if havok_path in seen_havok or not _inside(self.res_root, havok_path):
                continue
            seen_havok.add(havok_path)
            if not havok_path.is_file():
                continue
            try:
                havok_document = self.havok_worker.decode(
                    havok_path.read_bytes())
                self.havok_resources.append({
                    "path": havok_path,
                    "model_path": model["path"],
                    "document": havok_document,
                    "association": {
                        "method": "same_basename_companion",
                        "confidence": "inferred",
                    },
                    "error": None,
                })
            except Exception as exc:
                self.havok_resources.append({
                    "path": havok_path,
                    "model_path": model["path"],
                    "document": None,
                    "association": {
                        "method": "same_basename_companion",
                        "confidence": "inferred",
                    },
                    "error": "%s: %s" % (type(exc).__name__, exc),
                })
                self.diagnostics.append(
                    "Could not inspect optional Havok companion %s: %s" %
                    (havok_path.name, exc))

        if not self.model_resources:
            raise FileNotFoundError("No readable .model resource was loaded")
        if not self.visual_resources:
            raise ValueError(
                "No .visual_processed resource could be resolved in the .model parent chain")

        self.bounds = None
        for model in self.model_resources:
            model_bounds = _extract_bounds(model["root"], "visibilityBox")
            if model_bounds:
                self.bounds = model_bounds
                break
        if not self.bounds and self.visual_resources:
            self.bounds = _extract_bounds(
                self.visual_resources[0]["root"], "boundingBox")
        if not self.bounds:
            positions = [
                _transform_position(mesh.get("matrix34"), position)
                for mesh in self.meshes
                for position in mesh["positions"]
            ]
            self.bounds = _bounds_from_positions(positions)
        self._loaded_geometry_fingerprint = self._geometry_fingerprint()
        return self

    def validate(self):
        errors = []
        warnings = list(self.diagnostics)
        if not self.visual_resources:
            errors.append("No .visual_processed resource was resolved")
        if not self.primitive_resources:
            errors.append("No .primitives_processed resource was resolved")
        if not self.meshes:
            errors.append("No renderSet could be linked to a decoded primitive group")
        for item in self.primitive_resources:
            validation = validate_primitives_document(item["document"])
            errors.extend("%s: %s" % (item["path"].name, message)
                          for message in validation["errors"])
            warnings.extend("%s: %s" % (item["path"].name, message)
                            for message in validation["warnings"])
        for item in self.havok_resources:
            if item.get("error"):
                warnings.append("%s: %s" % (item["path"].name, item["error"]))
            else:
                warnings.append(
                    "%s: TAG0 header inspected; collision objects are preserved "
                    "but not yet decoded or regenerated." % item["path"].name)
        for mesh in self.meshes:
            if mesh["materials"] and len(mesh["materials"]) != len(mesh["primitive_groups"]):
                warnings.append(
                    "%s: %d material slots for %d primitive groups" %
                    (mesh["name"], len(mesh["materials"]),
                     len(mesh["primitive_groups"])))
        return {
            "valid": not errors, "errors": errors, "warnings": warnings,
            "mesh_count": len(self.meshes),
            "visual_count": len(self.visual_resources),
            "primitive_file_count": len(self.primitive_resources),
        }

    def _geometry_fingerprint(self):
        import json
        payload = []
        for mesh in self.meshes:
            payload.append({
                "id": mesh["id"],
                "records": mesh["records"],
                "indices": mesh["indices"],
                "groups": mesh["primitive_groups"],
            })
        encoded = json.dumps(
            payload, ensure_ascii=True, sort_keys=True,
            separators=(",", ":"), allow_nan=True).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def _refresh_bounds(self):
        # Do not rewrite valid original bounds on an untouched load/save cycle.
        if self._geometry_fingerprint() == getattr(
                self, "_loaded_geometry_fingerprint", None):
            return self.bounds
        bounds = _bounds_from_positions([
            _transform_position(mesh.get("matrix34"), record["position"])
            for mesh in self.meshes
            for record in mesh["records"]
        ])
        if bounds:
            visual_bounds_by_path = {}
            for visual in self.visual_resources:
                visual_positions = [
                    record["position"] for mesh in self.meshes
                    if mesh["visual_path"] == visual["path"]
                    for record in mesh["records"]
                ]
                visual_bounds = _bounds_from_positions(visual_positions)
                if visual_bounds:
                    visual_bounds_by_path[visual["path"]] = visual_bounds
                    if _update_bounds(
                            visual["root"], "boundingBox", visual_bounds):
                        _sync_xml_document(visual["document"], visual["root"])
            for primitive in self.primitive_resources:
                visual_bounds = visual_bounds_by_path.get(primitive.get("visual_path"))
                if visual_bounds:
                    scale = [
                        max(abs(float(visual_bounds["min"][axis])),
                            abs(float(visual_bounds["max"][axis]))) or 1.0
                        for axis in range(3)
                    ]
                    for section in primitive["document"].get("sections", []):
                        decoded = section.get("decoded", {})
                        if decoded.get("layout", {}).get(
                                "position_encoding") == "visual_bbox_snorm16":
                            decoded["position_scale"] = list(scale)
            for model in self.model_resources:
                model_positions = [
                    _transform_position(mesh.get("matrix34"), record["position"])
                    for mesh in self.meshes
                    if mesh["visual_path"] in model["visual_paths"]
                    for record in mesh["records"]
                ]
                model_bounds = _bounds_from_positions(model_positions)
                if model_bounds and _update_bounds(
                        model["root"], "visibilityBox", model_bounds):
                    _sync_xml_document(model["document"], model["root"])
            self.bounds = bounds
        return bounds

    def _encoded_resources(self):
        self._refresh_bounds()
        output = []
        seen = set()
        for model in self.model_resources:
            path = model["path"]
            if path not in seen:
                output.append((path, self.model_worker.encode(model["document"])))
                seen.add(path)
        for visual in self.visual_resources:
            path = visual["path"]
            if path not in seen:
                output.append((path, self.visual_worker.encode(visual["document"])))
                seen.add(path)
        for primitive in self.primitive_resources:
            path = primitive["path"]
            if path not in seen:
                output.append((path, encode_primitives_document(primitive["document"])))
                seen.add(path)
        return output

    def save(self):
        """Validate and replace the local model resource set with rollback copies."""
        validation = self.validate()
        if not validation["valid"]:
            raise ValueError("Model resource set is invalid: %s" %
                             "; ".join(validation["errors"]))
        resources = self._encoded_resources()
        staged = []
        backups = []
        replaced = []
        rollback_ok = True
        validation_after = None
        try:
            for path, payload in resources:
                if not _inside(self.res_root, path):
                    raise ValueError("Refusing to save outside project res: %s" % path)
                fd, temp_name = tempfile.mkstemp(
                    prefix=".model_stage_", dir=str(path.parent))
                with os.fdopen(fd, "wb") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                staged.append((path, Path(temp_name), payload))

                fd, backup_name = tempfile.mkstemp(
                    prefix=".model_backup_", dir=str(path.parent))
                os.close(fd)
                shutil.copy2(path, backup_name)
                backups.append((path, Path(backup_name)))

            # Re-parse every staged resource before touching any source file.
            for path, temp_path, payload in staged:
                if path.suffix.lower() == ".model":
                    self.model_worker.decode(payload)
                elif path.suffix.lower() == ".visual_processed":
                    self.visual_worker.decode(payload)
                elif path.suffix.lower() == ".primitives_processed":
                    decode_primitives_file(temp_path)

            for path, temp_path, _ in staged:
                os.replace(temp_path, path)
                replaced.append(path)
            # Re-open the complete linked set while rollback copies still exist.
            self.load()
            validation_after = self.validate()
            if not validation_after["valid"]:
                raise ValueError(
                    "Saved resource set failed post-write validation: %s" %
                    "; ".join(validation_after["errors"]))
        except Exception as save_error:
            backup_map = {path: backup for path, backup in backups}
            for path in reversed(replaced):
                backup = backup_map.get(path)
                if backup and backup.exists():
                    try:
                        restore = path.with_name(path.name + ".restore")
                        shutil.copy2(backup, restore)
                        os.replace(restore, path)
                    except Exception:
                        rollback_ok = False
            try:
                self.load()
            except Exception:
                rollback_ok = False
            if not rollback_ok:
                raise RuntimeError(
                    "Save failed and rollback was incomplete; "
                    "backup files were retained.") from save_error
            raise
        finally:
            for _, temp_path, _ in staged:
                try:
                    temp_path.unlink(missing_ok=True)
                except OSError:
                    pass
            if rollback_ok:
                for _, backup in backups:
                    try:
                        backup.unlink(missing_ok=True)
                    except OSError:
                        pass

        return {
            "status": "success",
            "saved_files": [
                {"path": str(path), "size": len(payload),
                 "sha256": hashlib.sha256(payload).hexdigest()}
                for path, payload in resources
            ],
            "validation": validation_after,
        }

    def import_obj(self, obj_path, mesh_index=0):
        """Replace one static, single-group mesh from a Wavefront OBJ file.

        Skinned meshes, dual-UV layouts and multi-primitive-group meshes are
        rejected rather than silently losing rigging, UV1 or material ranges.
        """
        mesh_index = int(mesh_index)
        if mesh_index < 0 or mesh_index >= len(self.meshes):
            raise IndexError("Selected mesh index is outside this model")
        mesh = self.meshes[mesh_index]
        vertex_document = mesh["vertex_section"]["decoded"]
        index_document = mesh["index_section"]["decoded"]
        layout = vertex_document.get("layout", {})
        if layout.get("bones"):
            raise ValueError(
                "OBJ import is disabled for skinned meshes; bone weights must be preserved.")
        if layout.get("uv_sets") != 1:
            raise ValueError(
                "OBJ import needs a single-UV vertex layout; UV1 must not be discarded.")
        if (mesh["source_group"].get("sections", {}).get("uv2") or
                mesh["source_group"].get("sections", {}).get("colour")):
            raise ValueError(
                "OBJ import cannot replace meshes with separate UV2/colour streams.")
        if len(index_document.get("groups", [])) != 1:
            raise ValueError(
                "OBJ import currently requires exactly one primitive group.")

        positions_source, uvs_source, normals_source = [], [], []
        records = []
        indices = []
        vertex_lookup = {}
        material_names = set()

        def add_obj_vertex(token):
            fields = token.split("/")
            if not fields or not fields[0]:
                raise ValueError("OBJ face has no position index")
            position_index = _obj_index(fields[0], len(positions_source))
            uv_index = (_obj_index(fields[1], len(uvs_source))
                        if len(fields) > 1 and fields[1] else None)
            normal_index = (_obj_index(fields[2], len(normals_source))
                            if len(fields) > 2 and fields[2] else None)
            key = (position_index, uv_index, normal_index)
            if key in vertex_lookup:
                return vertex_lookup[key]
            position = list(positions_source[position_index])
            uv = list(uvs_source[uv_index]) if uv_index is not None else [0.0, 0.0]
            normal = (list(normals_source[normal_index])
                      if normal_index is not None else None)
            vertex_index = len(records)
            vertex_lookup[key] = vertex_index
            records.append({
                "position": position, "uv0": uv, "normal": normal,
            })
            return vertex_index

        for line_number, line in enumerate(
                Path(obj_path).read_text(encoding="utf-8-sig").splitlines(), 1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            parts = stripped.split()
            kind = parts[0]
            try:
                if kind == "v" and len(parts) >= 4:
                    positions_source.append([float(x) for x in parts[1:4]])
                elif kind == "vt" and len(parts) >= 3:
                    uvs_source.append([float(parts[1]), float(parts[2])])
                elif kind == "vn" and len(parts) >= 4:
                    normals_source.append(_normalise([float(x) for x in parts[1:4]]))
                elif kind == "usemtl" and len(parts) > 1:
                    material_names.add(" ".join(parts[1:]))
                elif kind == "f" and len(parts) >= 4:
                    face = [add_obj_vertex(token) for token in parts[1:]]
                    for index in range(1, len(face) - 1):
                        indices.extend((face[0], face[index], face[index + 1]))
            except (ValueError, IndexError) as exc:
                raise ValueError("OBJ line %d: %s" % (line_number, exc)) from exc

        if len(material_names) > 1:
            raise ValueError(
                "OBJ contains multiple usemtl groups; split the import by material first.")
        if not records or not indices:
            raise ValueError("OBJ contains no triangle geometry")

        normal_acc = [[0.0, 0.0, 0.0] for _ in records]
        for offset in range(0, len(indices), 3):
            i0, i1, i2 = indices[offset:offset + 3]
            face_normal = _cross(
                _sub(records[i1]["position"], records[i0]["position"]),
                _sub(records[i2]["position"], records[i0]["position"]))
            for vertex_index in (i0, i1, i2):
                for axis in range(3):
                    normal_acc[vertex_index][axis] += face_normal[axis]
        for index, record in enumerate(records):
            if record["normal"] is None:
                record["normal"] = _normalise(normal_acc[index])
            else:
                record["normal"] = _normalise(record["normal"])

        tangents = binormals = None
        if layout.get("tangents"):
            tangents, binormals = _compute_tangent_space(
                [record["position"] for record in records],
                [record["normal"] for record in records],
                [record["uv0"] for record in records], indices)

        encoded_records = []
        for index, record in enumerate(records):
            item = {
                "index": index,
                "position": record["position"],
                "normal": record["normal"],
                "normal_packed_u32": None,
                "uv0": record["uv0"],
            }
            if layout.get("tangents"):
                item.update({
                    "tangent": tangents[index],
                    "binormal": binormals[index],
                    "tangent_packed_u32": None,
                    "binormal_packed_u32": None,
                })
            encoded_records.append(item)

        vertex_document["records"][:] = encoded_records
        vertex_document["count"] = len(encoded_records)

        if len(encoded_records) > 65535:
            index_document["format"] = "list32"
        index_document["index_width"] = (
            4 if index_document["format"] == "list32" else 2)
        index_document["indices"][:] = indices
        index_document["triangles"][:] = [
            indices[offset:offset + 3]
            for offset in range(0, len(indices), 3)
        ]
        index_document["index_count"] = len(indices)
        index_document["triangle_count"] = len(indices) // 3
        index_document["group_count"] = 1
        index_document["groups"][:] = [{
            "index": 0, "start_index": 0,
            "primitive_count": len(indices) // 3,
            "start_vertex": 0, "vertex_count": len(encoded_records),
        }]

        mesh["records"] = vertex_document["records"]
        mesh["positions"] = [record["position"] for record in encoded_records]
        mesh["normals"] = [record["normal"] for record in encoded_records]
        mesh["uv0"] = [record["uv0"] for record in encoded_records]
        mesh["indices"] = index_document["indices"]
        mesh["triangles"] = index_document["triangles"]
        mesh["primitive_groups"] = index_document["groups"]
        mesh["vertex_count"] = len(encoded_records)
        self._refresh_bounds()
        return {
            "mesh": mesh["name"], "vertices": len(encoded_records),
            "triangles": len(indices) // 3,
            "material": next(iter(material_names), None),
        }

    def export_readable_json(self, output_path):
        """Export the linked documents and decoded geometry as readable JSON."""
        output_path = Path(output_path).resolve()
        payload = {
            "schema": "wot-model-resource-set/v1",
            "root_model": self.model_path.relative_to(self.res_root).as_posix(),
            "bounds": self.bounds,
            "model_resources": [],
            "visual_resources": [],
            "primitive_resources": [],
            "havok_resources": [],
            "meshes": [],
            "diagnostics": list(self.diagnostics),
        }
        for model in self.model_resources:
            payload["model_resources"].append({
                "path": model["path"].relative_to(self.res_root).as_posix(),
                "parent": model.get("parent"),
                "extent": model.get("extent"),
                "document_root": _json_safe(model["root"]),
                "document": _json_safe(model["document"]),
                "sha256": hashlib.sha256(model["path"].read_bytes()).hexdigest(),
            })
        for visual in self.visual_resources:
            payload["visual_resources"].append({
                "path": visual["path"].relative_to(self.res_root).as_posix(),
                "model_paths": [
                    path.relative_to(self.res_root).as_posix()
                    for path in visual.get("model_paths", [])
                ],
                "reference": _json_safe(visual["reference"]),
                "document_root": _json_safe(visual["root"]),
                "document": _json_safe(visual["document"]),
                "sha256": hashlib.sha256(visual["path"].read_bytes()).hexdigest(),
            })
        for primitive in self.primitive_resources:
            payload["primitive_resources"].append({
                "path": primitive["path"].relative_to(self.res_root).as_posix(),
                "document": _json_safe(primitive["document"]),
                "sha256": hashlib.sha256(
                    primitive["path"].read_bytes()).hexdigest(),
            })
        for havok in self.havok_resources:
            payload["havok_resources"].append({
                "path": havok["path"].relative_to(self.res_root).as_posix(),
                "model_path": havok["model_path"].relative_to(
                    self.res_root).as_posix(),
                "association": _json_safe(havok["association"]),
                "document": _json_safe(havok["document"]),
                "error": havok["error"],
                "sha256": hashlib.sha256(
                    havok["path"].read_bytes()).hexdigest(),
            })
        for mesh in self.meshes:
            payload["meshes"].append({
                "id": mesh["id"],
                "name": mesh["name"],
                "model": mesh["model_path"].relative_to(
                    self.res_root).as_posix(),
                "visual": mesh["visual_path"].relative_to(
                    self.res_root).as_posix(),
                "primitives": mesh["primitives_path"].relative_to(
                    self.res_root).as_posix(),
                "render_set_index": mesh["render_set_index"],
                "node": mesh["node"],
                "matrix34": _json_safe(mesh["matrix34"]),
                "vertices_ref": mesh["vertices_ref"],
                "primitive_ref": mesh["primitive_ref"],
                "vertex_format": mesh["vertex_format"],
                "vertex_count": mesh["vertex_count"],
                "triangle_count": len(mesh["indices"]) // 3,
                "primitive_groups": _json_safe(mesh["primitive_groups"]),
                "materials": _json_safe(mesh["materials"]),
                "submeshes": _json_safe(mesh["submeshes"]),
                "section_refs": _json_safe(mesh["source_group"]["sections"]),
                "uv1_present": mesh["uv1"] is not None,
                "colours_present": mesh["colours"] is not None,
            })
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8", newline="\n") as stream:
            json.dump(
                _json_safe(payload), stream, ensure_ascii=False,
                indent=2, allow_nan=False)
            stream.write("\n")
        return {
            "path": str(output_path),
            "model_count": len(self.model_resources),
            "visual_count": len(self.visual_resources),
            "primitive_file_count": len(self.primitive_resources),
            "mesh_count": len(self.meshes),
        }

    def export_obj(self, output_path, mesh_indices=None):
        """Export visible linked geometry as OBJ; WoT metadata stays in source files."""
        chosen = (self.meshes if mesh_indices is None else
                  [self.meshes[index] for index in mesh_indices])
        lines = ["# Exported from linked WoT model resources"]
        vertex_base = 1
        for mesh in chosen:
            lines.append("o %s" % _obj_name(mesh["name"]))
            for position in mesh["positions"]:
                lines.append("v %.9g %.9g %.9g" %
                             tuple(float(x) for x in position))
            for uv in mesh["uv0"]:
                lines.append("vt %.9g %.9g" %
                             (float(uv[0]), float(uv[1])))
            for normal in mesh["normals"]:
                if normal is None:
                    lines.append("vn 0 0 1")
                else:
                    lines.append("vn %.9g %.9g %.9g" %
                                 tuple(float(x) for x in normal))
            for offset in range(0, len(mesh["indices"]), 3):
                a, b, c = (int(x) + vertex_base for x in mesh["indices"][offset:offset + 3])
                lines.append("f %d/%d/%d %d/%d/%d %d/%d/%d" %
                             (a, a, a, b, b, b, c, c, c))
            vertex_base += len(mesh["positions"])
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return {"path": str(destination), "mesh_count": len(chosen),
                "vertex_count": sum(len(mesh["positions"]) for mesh in chosen)}


def _obj_name(value):
    return "".join(ch if ch.isalnum() or ch in "_-" else "_" for ch in str(value)) or "mesh"


def _validated_vertex_position(values):
    """Parse three finite coordinates before mutating editable geometry."""
    try:
        values = tuple(values)
    except TypeError as exc:
        raise ValueError("A vertex position must contain three values.") from exc
    if len(values) != 3:
        raise ValueError("A vertex position must contain exactly three values.")
    try:
        position = [float(value) for value in values]
    except (TypeError, ValueError) as exc:
        raise ValueError("Vertex coordinates must be valid numbers.") from exc
    if not all(math.isfinite(value) for value in position):
        raise ValueError("Vertex coordinates must be finite numbers.")
    return position


class OrbitCamera:
    """Orbit/pan/zoom camera with a perspective projection."""

    def __init__(self):
        self.target = [0.0, 0.0, 0.0]
        self.distance = 5.0
        self.yaw = 225.0
        self.pitch = 25.0
        self.fov = 45.0
        self.radius = 1.0

    def fit(self, bounds):
        if not bounds:
            self.target = [0.0, 0.0, 0.0]
            self.radius = 1.0
            self.distance = 3.0
            return
        low, high = bounds["min"], bounds["max"]
        self.target = [(float(low[i]) + float(high[i])) * 0.5
                       for i in range(3)]
        half = [(float(high[i]) - float(low[i])) * 0.5
                for i in range(3)]
        self.radius = max(math.sqrt(_dot(half, half)), 0.05)
        self.distance = self.radius / max(
            math.sin(math.radians(self.fov * 0.5)), 0.1) * 1.25

    def basis(self):
        yaw = math.radians(self.yaw)
        pitch = math.radians(max(-89.0, min(89.0, self.pitch)))
        offset = [
            self.distance * math.cos(pitch) * math.sin(yaw),
            self.distance * math.sin(pitch),
            self.distance * math.cos(pitch) * math.cos(yaw),
        ]
        eye = [self.target[i] + offset[i] for i in range(3)]
        forward = _normalise(_sub(self.target, eye))
        right = _normalise(_cross(forward, [0.0, 1.0, 0.0]))
        up = _normalise(_cross(right, forward))
        return eye, right, up, forward

    def project(self, point, width, height):
        eye, right, up, forward = self.basis()
        relative = _sub(point, eye)
        depth = _dot(relative, forward)
        if depth <= max(self.radius * 0.002, 0.001):
            return None
        focal = (max(height, 1) * 0.5 /
                 math.tan(math.radians(self.fov * 0.5)))
        x = width * 0.5 + _dot(relative, right) * focal / depth
        y = height * 0.5 - _dot(relative, up) * focal / depth
        return x, y, depth

    def orbit(self, dx, dy):
        self.yaw += dx * 0.45
        self.pitch = max(-89.0, min(89.0, self.pitch + dy * 0.45))

    def pan(self, dx, dy):
        _, right, up, _ = self.basis()
        scale = self.distance * 0.0018
        for index in range(3):
            self.target[index] -= right[index] * dx * scale
            self.target[index] += up[index] * dy * scale

    def zoom(self, steps):
        self.distance *= math.exp(-steps * 0.12)
        self.distance = max(self.radius * 0.08,
                            min(self.radius * 500.0, self.distance))


class ModelViewerWindow:
    """Open a local model set in an interactive 3D preview/editor."""

    MAX_PREVIEW_TRIANGLES = 3500
    MAX_LOG_LINES = 2000

    def __init__(self, parent, model_path, res_root):
        self.parent = parent
        self.model_path = Path(model_path).resolve()
        self.res_root = Path(res_root).resolve()
        self.model = ModelResourceSet(self.model_path, self.res_root)
        self.camera = OrbitCamera()
        self.camera.fit(self.model.bounds)
        self.selected_mesh_index = 0
        self.drag_mode = None
        self.last_pointer = None
        self.wireframe = tk.BooleanVar(value=False)
        self.is_dirty = False
        self.exit_callback = None

        self.window = tk.Toplevel(parent)
        self.window.title("Model Viewer / Editor — %s" % self.model_path.name)
        self.window.geometry("1280x820")
        self.window.minsize(900, 620)
        self.window.transient(parent)
        self.window.protocol("WM_DELETE_WINDOW", self._close)
        self._build()
        self._log("Loaded model resource set: %s" % self.model_path)
        self._populate_meshes()
        self._select_mesh(0)
        self._render()

    def _build(self):
        self._build_menu()
        outer = ttk.Frame(self.window, padding=8)
        outer.pack(fill="both", expand=True)

        toolbar = ttk.Frame(outer)
        toolbar.pack(fill="x", pady=(0, 6))
        ttk.Button(toolbar, text="Open", command=self._open_model).pack(
            side="left", padx=(0, 4))
        ttk.Button(toolbar, text="Save", command=self._save).pack(
            side="left", padx=4)
        ttk.Button(toolbar, text="Fit model", command=self._fit).pack(
            side="left", padx=4)
        ttk.Checkbutton(
            toolbar, text="Wireframe", variable=self.wireframe,
            command=self._render).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Export OBJ",
                   command=self._export_obj).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Export decoded JSON",
                   command=self._export_json).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Import OBJ into selected mesh",
                   command=self._import_obj).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Reload",
                   command=self._reload).pack(side="left", padx=4)

        panes = ttk.Panedwindow(outer, orient="horizontal")
        panes.pack(fill="both", expand=True)
        left = ttk.Frame(panes, width=220)
        center = ttk.Frame(panes)
        right = ttk.Frame(panes, width=245)
        panes.add(left, weight=1)
        panes.add(center, weight=4)
        panes.add(right, weight=1)

        ttk.Label(left, text="Model meshes").pack(anchor="w", pady=(0, 4))
        self.mesh_tree = ttk.Treeview(
            left, columns=("vertices", "triangles"), show="tree headings",
            selectmode="browse")
        self.mesh_tree.heading("#0", text="Render set")
        self.mesh_tree.heading("vertices", text="Verts")
        self.mesh_tree.heading("triangles", text="Tris")
        self.mesh_tree.column("#0", width=150)
        self.mesh_tree.column("vertices", width=55, anchor="e")
        self.mesh_tree.column("triangles", width=55, anchor="e")
        self.mesh_tree.pack(fill="both", expand=True)
        self.mesh_tree.bind("<<TreeviewSelect>>", self._on_mesh_selected)

        self.canvas = tk.Canvas(
            center, background="#20242a", highlightthickness=0,
            takefocus=True)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda _event: self._render())
        self.canvas.bind("<ButtonPress-1>", self._mouse_down_orbit)
        self.canvas.bind("<B1-Motion>", self._mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self._mouse_up)
        self.canvas.bind("<ButtonPress-3>", self._mouse_down_pan)
        self.canvas.bind("<B3-Motion>", self._mouse_move)
        self.canvas.bind("<ButtonRelease-3>", self._mouse_up)
        self.canvas.bind("<ButtonPress-2>", lambda _event: self._fit())
        self.canvas.bind("<MouseWheel>", self._mouse_wheel)
        self.canvas.bind("<Button-4>", lambda _event: self._zoom(1))
        self.canvas.bind("<Button-5>", lambda _event: self._zoom(-1))
        self.canvas.bind("<KeyPress-r>", lambda _event: self._fit())
        self.canvas.bind("<KeyPress-w>", self._toggle_wireframe)

        ttk.Label(
            right, text="Selected mesh",
            font=("Courier New", 9, "bold")).pack(anchor="w", pady=(0, 5))
        self.mesh_info = tk.Text(
            right, height=8, width=28, wrap="word", state="disabled")
        self.mesh_info.pack(fill="x", pady=(0, 10))

        edit = ttk.LabelFrame(right, text="Edit vertex position", padding=8)
        edit.pack(fill="x")
        self.vertex_index = tk.StringVar(value="0")
        self.vertex_x = tk.StringVar()
        self.vertex_y = tk.StringVar()
        self.vertex_z = tk.StringVar()
        for label, variable in (
                ("Index", self.vertex_index), ("X", self.vertex_x),
                ("Y", self.vertex_y), ("Z", self.vertex_z)):
            row = ttk.Frame(edit)
            row.pack(fill="x", pady=2)
            ttk.Label(row, text=label, width=7).pack(side="left")
            ttk.Entry(row, textvariable=variable, width=15).pack(
                side="left", fill="x", expand=True)
        ttk.Button(edit, text="Apply vertex",
                   command=self._apply_vertex).pack(fill="x", pady=(6, 0))
        ttk.Button(edit, text="Load vertex values",
                   command=self._load_vertex).pack(fill="x", pady=(4, 0))

        ttk.Label(
            right,
            text=("Mouse: left-drag orbit, right-drag pan, wheel zoom, "
                  "middle-click fit. R = fit, W = wireframe."),
            wraplength=220, justify="left").pack(anchor="w", pady=(12, 0))

        log_frame = ttk.LabelFrame(outer, text="Operation log", padding=4)
        log_frame.pack(fill="x", pady=(6, 0))
        log_body = ttk.Frame(log_frame)
        log_body.pack(fill="x", expand=False)
        self.log_text = tk.Text(
            log_body, height=5, wrap="word", state="disabled",
            font=("Courier New", 8))
        log_scroll = ttk.Scrollbar(
            log_body, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scroll.set)
        self.log_text.pack(side="left", fill="both", expand=True)
        log_scroll.pack(side="right", fill="y")

        self.status_var = tk.StringVar(value="")
        ttk.Label(outer, textvariable=self.status_var, anchor="w").pack(
            fill="x", pady=(6, 0))

    def _build_menu(self):
        menu = tk.Menu(self.window)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="Open model...", accelerator="Ctrl+O",
                              command=self._open_model)
        file_menu.add_command(label="Save resources", accelerator="Ctrl+S",
                              command=self._save)
        file_menu.add_separator()
        file_menu.add_command(label="Import OBJ...", command=self._import_obj)
        file_menu.add_command(label="Export OBJ...", command=self._export_obj)
        file_menu.add_command(label="Export decoded JSON...", command=self._export_json)
        file_menu.add_separator()
        file_menu.add_command(label="Reload model", command=self._reload)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self._request_exit)
        menu.add_cascade(label="File", menu=file_menu)

        view_menu = tk.Menu(menu, tearoff=False)
        view_menu.add_command(label="Fit model", command=self._fit)
        view_menu.add_checkbutton(label="Wireframe", variable=self.wireframe,
                                  command=self._render)
        menu.add_cascade(label="View", menu=view_menu)
        self.window.configure(menu=menu)
        self.window.bind_all("<Control-o>", lambda _event: self._open_model())
        self.window.bind_all("<Control-s>", lambda _event: self._save())

    def _log(self, message, level="INFO"):
        if not hasattr(self, "log_text") or not self.log_text.winfo_exists():
            return
        stamp = time.strftime("%H:%M:%S")
        self.log_text.configure(state="normal")
        self.log_text.insert("end", "[%s] %-5s %s\n" % (stamp, level, message))
        line_count = int(self.log_text.index("end-1c").split(".")[0])
        excess = line_count - self.MAX_LOG_LINES
        if excess > 0:
            self.log_text.delete("1.0", "%d.0" % (excess + 1))
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _set_dirty(self, dirty=True):
        self.is_dirty = bool(dirty)
        marker = "*" if self.is_dirty else ""
        self.window.title("Model Viewer / Editor%s — %s" %
                          (marker, self.model_path.name))

    def _confirm_pending_changes(self, action):
        if not self.is_dirty:
            return True
        answer = messagebox.askyesnocancel(
            "Unsaved changes",
            "There are unsaved model edits. Save the three linked resources before %s?" % action,
            parent=self.window)
        if answer is None:
            return False
        if answer:
            self._save()
            return not self.is_dirty
        return True

    def _open_model(self):
        if not self._confirm_pending_changes("opening another model"):
            return
        source = filedialog.askopenfilename(
            parent=self.window, title="Open WoT model resource",
            initialdir=str(self.res_root),
            filetypes=(("WoT model files", "*.model"), ("All files", "*.*")))
        if not source:
            return
        selected = Path(source).resolve()
        if selected.suffix.lower() != ".model":
            messagebox.showerror("Open model", "Select a .model file.", parent=self.window)
            return
        if not _inside(self.res_root, selected):
            messagebox.showerror(
                "Open model", "Only files inside the project res workspace can be edited.",
                parent=self.window)
            return
        try:
            replacement = ModelResourceSet(selected, self.res_root)
            self.model = replacement
            self.model_path = selected
            self.selected_mesh_index = 0
            self.camera.fit(self.model.bounds)
            self._set_dirty(False)
            self._populate_meshes()
            self._select_mesh(0)
            self._render()
            self._log("Opened model resource set: %s" % selected)
        except Exception as exc:
            self._log("Open failed: %s" % exc, "ERROR")
            messagebox.showerror("Open model", str(exc), parent=self.window)

    def _populate_meshes(self):
        for item in self.mesh_tree.get_children(""):
            self.mesh_tree.delete(item)
        for index, mesh in enumerate(self.model.meshes):
            self.mesh_tree.insert(
                "", "end", iid=str(index),
                text=mesh["name"],
                values=(mesh["vertex_count"], len(mesh["indices"]) // 3))
        summary = "%d mesh(es), %d vertices, %d triangles" % (
            len(self.model.meshes),
            sum(mesh["vertex_count"] for mesh in self.model.meshes),
            sum(len(mesh["indices"]) // 3 for mesh in self.model.meshes))
        havok_items = self.model.havok_resources
        if havok_items:
            havok_versions = [
                item["document"]["sdk_version"]
                for item in havok_items if item.get("document")
                and item["document"].get("sdk_version")
            ]
            version_text = ", ".join(sorted(set(havok_versions))) or "unknown SDK"
            summary += " | Havok TAG0: %s (preserved, not edited)" % version_text
        if self.model.diagnostics:
            self.status_var.set("Loaded with warnings: %s | %s" % (
                " | ".join(self.model.diagnostics[:2]), summary))
        else:
            self.status_var.set(summary)

    def _select_mesh(self, index):
        if not self.model.meshes:
            self.selected_mesh_index = -1
            return
        index = max(0, min(len(self.model.meshes) - 1, int(index)))
        self.selected_mesh_index = index
        item = str(index)
        if self.mesh_tree.exists(item):
            self.mesh_tree.selection_set(item)
            self.mesh_tree.see(item)
        mesh = self.model.meshes[index]
        lines = [
            "Name: %s" % mesh["name"],
            "Node: %s" % (mesh["node"] or "(none)"),
            "Vertex format: %s" % mesh["vertex_format"],
            "Vertices: %d" % mesh["vertex_count"],
            "Triangles: %d" % (len(mesh["indices"]) // 3),
            "Primitive groups: %d" % len(mesh["primitive_groups"]),
            "Materials: %d" % len(mesh["materials"]),
            "UV2: %s" % ("yes" if mesh["uv1"] is not None else "no"),
            "Vertex colours: %s" % ("yes" if mesh["colours"] is not None else "no"),
            "Visual: %s" % Path(mesh["visual_path"]).name,
            "Primitives: %s" % Path(mesh["primitives_path"]).name,
        ]
        self.mesh_info.configure(state="normal")
        self.mesh_info.delete("1.0", "end")
        self.mesh_info.insert("1.0", "\n".join(lines))
        self.mesh_info.configure(state="disabled")
        self._load_vertex()
        self._render()

    def _on_mesh_selected(self, _event=None):
        selection = self.mesh_tree.selection()
        if selection:
            self._select_mesh(int(selection[0]))

    def _current_mesh(self):
        if self.selected_mesh_index < 0 or not self.model.meshes:
            return None
        return self.model.meshes[self.selected_mesh_index]

    def _load_vertex(self):
        mesh = self._current_mesh()
        if mesh is None:
            return
        try:
            index = int(self.vertex_index.get())
        except ValueError:
            index = 0
        if index < 0 or index >= len(mesh["records"]):
            self.status_var.set("Vertex index is outside the selected mesh.")
            return
        position = mesh["records"][index]["position"]
        self.vertex_x.set("%.9g" % position[0])
        self.vertex_y.set("%.9g" % position[1])
        self.vertex_z.set("%.9g" % position[2])

    def _apply_vertex(self):
        mesh = self._current_mesh()
        if mesh is None:
            return
        try:
            index = int(self.vertex_index.get())
            position = _validated_vertex_position((
                self.vertex_x.get(), self.vertex_y.get(), self.vertex_z.get()
            ))
            if index < 0 or index >= len(mesh["records"]):
                raise ValueError("Vertex index is outside the selected mesh")
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Edit vertex", str(exc), parent=self.window)
            return
        record = mesh["records"][index]
        record["position"][:] = position
        self._set_dirty(True)
        self._log("Edited vertex %d in mesh %s" % (index, mesh["name"]))
        self.status_var.set(
            "Edited vertex %d in %s. Save to write the three game resources." %
            (index, mesh["name"]))
        self._render()

    def _fit(self):
        self.camera.fit(self.model.bounds)
        self._render()

    def _toggle_wireframe(self, _event=None):
        self.wireframe.set(not self.wireframe.get())
        self._render()

    def _mouse_down_orbit(self, event):
        self.drag_mode = "orbit"
        self.last_pointer = (event.x, event.y)
        self.canvas.focus_set()

    def _mouse_down_pan(self, event):
        self.drag_mode = "pan"
        self.last_pointer = (event.x, event.y)
        self.canvas.focus_set()

    def _mouse_move(self, event):
        if self.last_pointer is None:
            return
        old_x, old_y = self.last_pointer
        dx, dy = event.x - old_x, event.y - old_y
        self.last_pointer = (event.x, event.y)
        if self.drag_mode == "orbit":
            self.camera.orbit(dx, dy)
        elif self.drag_mode == "pan":
            self.camera.pan(dx, dy)
        self._render()

    def _mouse_up(self, _event):
        self.drag_mode = None
        self.last_pointer = None

    def _mouse_wheel(self, event):
        delta = getattr(event, "delta", 0)
        self._zoom(1 if delta > 0 else -1)

    def _zoom(self, steps):
        self.camera.zoom(steps)
        self._render()

    def _transform_point(self, mesh, position):
        matrix = mesh.get("matrix34")
        if not matrix:
            return [float(x) for x in position]
        x, y, z = (float(v) for v in position)
        return [
            x * matrix[0][0] + y * matrix[1][0] + z * matrix[2][0] + matrix[3][0],
            x * matrix[0][1] + y * matrix[1][1] + z * matrix[2][1] + matrix[3][1],
            x * matrix[0][2] + y * matrix[1][2] + z * matrix[2][2] + matrix[3][2],
        ]

    def _render(self):
        if not hasattr(self, "canvas") or not self.canvas.winfo_exists():
            return
        self.canvas.delete("all")
        width = max(self.canvas.winfo_width(), 1)
        height = max(self.canvas.winfo_height(), 1)
        self._draw_grid(width, height)
        draw_items = []
        preview_total = 0

        mesh_budget = max(
            1, self.MAX_PREVIEW_TRIANGLES // max(1, len(self.model.meshes)))
        for mesh_index, mesh in enumerate(self.model.meshes):
            records = mesh["records"]
            world = [self._transform_point(mesh, record["position"])
                     for record in records]
            indices = mesh["indices"]
            triangle_count = len(indices) // 3
            step = max(1, math.ceil(triangle_count / float(mesh_budget)))
            preview_total += math.ceil(triangle_count / float(step))
            for triangle_index in range(0, triangle_count, step):
                offset = triangle_index * 3
                tri_indices = indices[offset:offset + 3]
                if len(tri_indices) != 3:
                    continue
                if any(int(i) < 0 or int(i) >= len(world) for i in tri_indices):
                    continue
                points = [world[int(i)] for i in tri_indices]
                projected = [
                    self.camera.project(point, width, height)
                    for point in points
                ]
                if any(item is None for item in projected):
                    continue
                depth = sum(item[2] for item in projected) / 3.0
                edge_a = _sub(points[1], points[0])
                edge_b = _sub(points[2], points[0])
                face_normal = _normalise(_cross(edge_a, edge_b))
                light = _normalise([-0.35, 0.85, -0.4])
                shade = max(0.12, min(1.0, 0.35 + 0.65 * abs(_dot(face_normal, light))))
                level = int(55 + shade * 155)
                fill = "#%02x%02x%02x" % (level, level, level)
                coords = [component for item in projected
                          for component in item[:2]]
                draw_items.append((
                    depth, coords, fill, mesh_index == self.selected_mesh_index))

        # Painter's algorithm: far triangles first.
        draw_items.sort(key=lambda item: item[0], reverse=True)
        for _, coords, fill, selected in draw_items:
            outline = "#f0c45a" if selected else fill
            if self.wireframe.get():
                self.canvas.create_polygon(
                    coords, fill="", outline=outline, width=1)
            else:
                self.canvas.create_polygon(
                    coords, fill=fill, outline=outline if selected else fill,
                    width=1 if selected else 0)

        if preview_total and sum(
                len(mesh["indices"]) // 3 for mesh in self.model.meshes
        ) > self.MAX_PREVIEW_TRIANGLES:
            self.canvas.create_text(
                10, 10, anchor="nw", fill="#f0d58a",
                text="Preview is decimated; source geometry is unchanged.")

    def _draw_grid(self, width, height):
        extent = max(self.camera.radius * 2.0, 2.0)
        step = max(1.0, extent / 10.0)
        limit = int(math.ceil(extent / step))
        for index in range(-limit, limit + 1):
            value = index * step
            for start, end in (
                    ([-extent, 0.0, value], [extent, 0.0, value]),
                    ([value, 0.0, -extent], [value, 0.0, extent])):
                a = self.camera.project(start, width, height)
                b = self.camera.project(end, width, height)
                if a and b:
                    self.canvas.create_line(
                        a[0], a[1], b[0], b[1], fill="#343a42", width=1)
        axes = (
            ([0.0, 0.0, 0.0], [extent, 0.0, 0.0], "#c96c6c"),
            ([0.0, 0.0, 0.0], [0.0, extent, 0.0], "#76bd83"),
            ([0.0, 0.0, 0.0], [0.0, 0.0, extent], "#6e9fda"),
        )
        for start, end, color in axes:
            a = self.camera.project(start, width, height)
            b = self.camera.project(end, width, height)
            if a and b:
                self.canvas.create_line(
                    a[0], a[1], b[0], b[1], fill=color, width=2)

    def _save(self):
        try:
            result = self.model.save()
            self._populate_meshes()
            self._select_mesh(max(0, self.selected_mesh_index))
            saved = len(result.get("saved_files", []))
            havok_note = (
                " Havok collision data was preserved unchanged."
                if self.model.havok_resources else "")
            self._set_dirty(False)
            self.status_var.set(
                "Saved and reloaded %d editable resource files.%s" %
                (saved, havok_note))
            self._log("Saved %d linked resource files; post-save validation passed." % saved)
        except Exception as exc:
            self._log("Save failed: %s" % exc, "ERROR")
            messagebox.showerror("Save model", str(exc), parent=self.window)

    def _export_json(self):
        destination = filedialog.asksaveasfilename(
            parent=self.window, title="Export decoded model resource set",
            initialdir=str(self.model_path.parent),
            initialfile=self.model_path.stem + "_decoded.json",
            defaultextension=".json",
            filetypes=(("JSON document", "*.json"), ("All files", "*.*")))
        if not destination:
            return
        try:
            result = self.model.export_readable_json(destination)
            self.status_var.set(
                "Exported readable JSON: %d model(s), %d visual(s), "
                "%d primitive file(s), %d mesh(es)." %
                (result["model_count"], result["visual_count"],
                 result["primitive_file_count"], result["mesh_count"]))
            self._log("Exported decoded JSON to %s" % destination)
        except Exception as exc:
            self._log("JSON export failed: %s" % exc, "ERROR")
            messagebox.showerror(
                "Export decoded JSON", str(exc), parent=self.window)

    def _import_obj(self):
        if self.selected_mesh_index < 0:
            return
        source = filedialog.askopenfilename(
            parent=self.window, title="Import OBJ into selected mesh",
            initialdir=str(self.model_path.parent),
            filetypes=(("Wavefront OBJ", "*.obj"), ("All files", "*.*")))
        if not source:
            return
        try:
            result = self.model.import_obj(source, self.selected_mesh_index)
            self.camera.fit(self.model.bounds)
            self._populate_meshes()
            self._select_mesh(self.selected_mesh_index)
            self._set_dirty(True)
            self.status_var.set(
                "Imported %d vertices / %d triangles into %s. Save to write WoT files." %
                (result["vertices"], result["triangles"], result["mesh"]))
            self._log("Imported OBJ: %d vertices, %d triangles into %s" %
                      (result["vertices"], result["triangles"], result["mesh"]))
            self._render()
        except Exception as exc:
            self._log("OBJ import failed: %s" % exc, "ERROR")
            messagebox.showerror("Import OBJ", str(exc), parent=self.window)

    def _export_obj(self):
        destination = filedialog.asksaveasfilename(
            parent=self.window, title="Export model geometry to OBJ",
            initialdir=str(self.model_path.parent),
            initialfile=self.model_path.stem + ".obj",
            defaultextension=".obj",
            filetypes=(("Wavefront OBJ", "*.obj"), ("All files", "*.*")))
        if not destination:
            return
        try:
            result = self.model.export_obj(destination)
            self.status_var.set(
                "Exported %d mesh(es), %d vertices to %s" %
                (result["mesh_count"], result["vertex_count"], destination))
            self._log("Exported OBJ to %s" % destination)
        except Exception as exc:
            self._log("OBJ export failed: %s" % exc, "ERROR")
            messagebox.showerror("Export OBJ", str(exc), parent=self.window)

    def _reload(self):
        if not self._confirm_pending_changes("reloading this model"):
            return
        try:
            self.model = ModelResourceSet(self.model_path, self.res_root)
            self._set_dirty(False)
            self._log("Reloaded source resources from disk.")
            self.camera.fit(self.model.bounds)
            self._populate_meshes()
            self._select_mesh(0)
            self._render()
        except Exception as exc:
            self._log("Reload failed: %s" % exc, "ERROR")
            messagebox.showerror("Reload model", str(exc), parent=self.window)

    def _request_exit(self):
        if callable(self.exit_callback):
            self.exit_callback()
        else:
            self._close()

    def _close(self):
        if not self._confirm_pending_changes("closing the editor"):
            return False
        self._log("Closing model editor.")
        self.window.destroy()
        return True


class ModelEditor:
    """Own the model-editor launch workflow and its standalone window."""

    def __init__(self, parent, res_root):
        self.parent = parent
        self.res_root = Path(res_root).resolve()
        self.res_root.mkdir(parents=True, exist_ok=True)
        self.viewer = None

    def open(self, model_path=None):
        """Open a .model resource from the project res workspace."""
        if model_path is None:
            model_path = filedialog.askopenfilename(
                parent=self.parent,
                title="Open WoT model resource",
                initialdir=str(self.res_root),
                filetypes=(
                    ("WoT model files", "*.model"),
                    ("All files", "*.*"),
                ),
            )
        if not model_path:
            return None

        selected = Path(model_path).resolve()
        if selected.suffix.lower() != ".model":
            raise ValueError("Select a .model file to open a linked WoT model.")
        try:
            selected.relative_to(self.res_root)
        except ValueError:
            raise ValueError(
                "Model editing is restricted to the project res workspace."
            )

        self.viewer = ModelViewerWindow(
            self.parent, selected, self.res_root)
        return self.viewer


def open_model_editor(parent, res_root, model_path=None):
    """Convenience entry point used by the main application."""
    editor = ModelEditor(parent, res_root)
    return editor.open(model_path)


__all__ = [
    "ModelEditor", "ModelResourceSet", "ModelViewerWindow", "OrbitCamera",
    "open_model_editor", "_node_transforms", "main",
]


def main(argv=None):
    """Run the model editor in its own Tk application process."""
    import argparse

    parser = argparse.ArgumentParser(
        description="WoT model viewer and editor"
    )
    default_res = Path(__file__).resolve().parent.parent / "res"
    parser.add_argument(
        "--res-root",
        default=str(default_res),
        help="Project resource workspace (original game resources stay read-only)",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="Optional .model file inside the resource workspace",
    )
    args = parser.parse_args(argv)

    res_root = Path(args.res_root).expanduser().resolve()
    res_root.mkdir(parents=True, exist_ok=True)

    root = tk.Tk()
    root.withdraw()
    editor = ModelEditor(root, res_root)
    try:
        viewer = editor.open(args.model)
        if viewer is None:
            root.destroy()
            return 0

        def close_editor():
            if viewer._close() and root.winfo_exists():
                root.destroy()

        viewer.exit_callback = close_editor
        viewer.window.protocol("WM_DELETE_WINDOW", close_editor)
        root.mainloop()
        return 0
    except Exception as exc:
        try:
            messagebox.showerror("Model editor", str(exc), parent=root)
        finally:
            root.destroy()
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
