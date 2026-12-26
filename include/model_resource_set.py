"""Join .model, .visual_processed and .primitives_processed into one editable scene.

The three source files remain independent typed documents.  This module only
resolves their explicit resource references and exposes a linked scene view;
it does not flatten the original BigWorld data model.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

from .model_worker import ModelWorker
from .visual_processed_worker import VisualProcessedWorker
from .primitives_processed_worker import (
    decode_file as decode_primitives_file,
    encode_document as encode_primitives_document,
    validate_document as validate_primitives_document,
)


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


def _node_transforms(root):
    result = {}
    for _, node in _walk(root):
        if _name(node) != "node":
            continue
        identifier = _value(_one(node, "identifier"))
        transform = _one(node, "transform")
        matrix = _matrix34(transform) if transform is not None else None
        if isinstance(identifier, str) and identifier:
            result[identifier] = matrix
    return result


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
        self.model_document = None
        self.visual_resources = []
        self.primitive_resources = []
        self.meshes = []
        self.node_transforms = {}
        self.bounds = None
        self.diagnostics = []
        self.load()

    def load(self):
        self.model_document = self.model_worker.decode(self.model_path.read_bytes())
        model_root = _typed_root(self.model_document, "BigWorldModelXML")
        references = _model_visual_references(self.model_document)
        if not references:
            raise ValueError(".model has no nodefullVisual/nodelessVisual reference")
        self.visual_resources = []
        self.primitive_resources = []
        self.meshes = []
        self.node_transforms = {}
        self.diagnostics = []

        for reference in references:
            visual_path = _resolve_file(
                self.res_root, reference["path"],
                (".visual_processed", ".visual"))
            if visual_path.suffix.lower() != ".visual_processed":
                self.diagnostics.append(
                    "Legacy .visual reference is not decoded by this processed-resource loader: %s" %
                    visual_path)
                continue
            visual_document = self.visual_worker.decode(visual_path.read_bytes())
            primitive_path = visual_path.with_suffix(".primitives_processed")
            if not _inside(self.res_root, primitive_path) or not primitive_path.is_file():
                raise FileNotFoundError(
                    "Companion .primitives_processed not found for %s" % visual_path)
            primitive_document = decode_primitives_file(primitive_path)
            visual_root = _typed_root(
                visual_document, "BigWorldVisualProcessedXML")
            section_map = _primitive_section_map(primitive_document)
            transforms = _node_transforms(visual_root)
            self.node_transforms.update(transforms)
            visual_record = {
                "reference": reference, "path": visual_path,
                "document": visual_document, "root": visual_root,
            }
            primitive_record = {
                "path": primitive_path, "document": primitive_document,
                "section_map": section_map,
            }
            self.visual_resources.append(visual_record)
            self.primitive_resources.append(primitive_record)

            for render_index, render_set in enumerate(
                    [node for _, node in _walk(visual_root)
                     if _name(node) == "renderSet"]):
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
                        "%s renderSet[%d] geometry refs %r / %r did not match a primitive section pair" %
                        (visual_path.name, render_index, vertices_ref, primitive_ref))
                    continue
                mapping = group["sections"]
                vertex_section = section_map[mapping["vertices"]]
                index_section = section_map[mapping["indices"]]
                vertices = vertex_section.get("decoded", {})
                indices = index_section.get("decoded", {})
                if vertices.get("status") != "decoded" or indices.get("status") != "decoded":
                    self.diagnostics.append(
                        "%s renderSet[%d] uses an unknown vertex/index layout" %
                        (visual_path.name, render_index))
                    continue
                node_name = _value(_one(render_set, "node"))
                material_nodes = _named(geometry, "primitiveGroup")
                materials = [_material_data(node) for node in material_nodes]
                mesh = {
                    "id": "%s:%d:%s" % (visual_path.as_posix(), render_index,
                                        group.get("name", "")),
                    "name": group.get("name") or visual_path.stem,
                    "model_path": self.model_path,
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
                    "positions": [record["position"] for record in vertices.get("records", [])],
                    "normals": [record.get("normal") for record in vertices.get("records", [])],
                    "uv0": [record.get("uv0") for record in vertices.get("records", [])],
                    "indices": indices.get("indices", []),
                    "triangles": indices.get("triangles", []),
                    "primitive_groups": indices.get("groups", []),
                    "materials": materials,
                    "streams": [_value(item) for item in _named(geometry, "stream")],
                    "source_group": group,
                    "vertex_section": vertex_section,
                    "index_section": index_section,
                    "visual_document": visual_document,
                    "primitive_document": primitive_document,
                }
                self.meshes.append(mesh)

        self.bounds = _extract_bounds(model_root, "visibilityBox")
        if not self.bounds and self.visual_resources:
            self.bounds = _extract_bounds(
                self.visual_resources[0]["root"], "boundingBox")
        if not self.bounds:
            positions = [position for mesh in self.meshes
                         for position in mesh["positions"]]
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
            record["position"] for mesh in self.meshes
            for record in mesh["records"]
        ])
        if bounds:
            for visual in self.visual_resources:
                visual_positions = [
                    record["position"] for mesh in self.meshes
                    if mesh["visual_path"] == visual["path"]
                    for record in mesh["records"]
                ]
                _update_bounds(
                    visual["root"], "boundingBox",
                    _bounds_from_positions(visual_positions))
            model_root = _typed_root(self.model_document, "BigWorldModelXML")
            _update_bounds(model_root, "visibilityBox", bounds)
            self.bounds = bounds
        return bounds

    def _encoded_resources(self):
        self._refresh_bounds()
        output = [(self.model_path,
                   self.model_worker.encode(self.model_document))]
        seen = {self.model_path}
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
        except Exception:
            backup_map = {path: backup for path, backup in backups}
            for path in reversed(replaced):
                backup = backup_map.get(path)
                if backup and backup.exists():
                    restore = path.with_name(path.name + ".restore")
                    shutil.copy2(backup, restore)
                    os.replace(restore, path)
            raise
        finally:
            for _, temp_path, _ in staged:
                try:
                    temp_path.unlink(missing_ok=True)
                except OSError:
                    pass
            for _, backup in backups:
                try:
                    backup.unlink(missing_ok=True)
                except OSError:
                    pass

        self.load()
        return {
            "status": "success",
            "saved_files": [
                {"path": str(path), "size": len(payload),
                 "sha256": hashlib.sha256(payload).hexdigest()}
                for path, payload in resources
            ],
            "validation": self.validate(),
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
