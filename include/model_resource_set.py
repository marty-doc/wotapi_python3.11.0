"""Join .model, .visual_processed and .primitives_processed into one editable scene.

The three source files remain independent typed documents.  This module only
resolves their explicit resource references and exposes a linked scene view;
it does not flatten the original BigWorld data model.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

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


__all__ = ["ModelResourceSet"]
