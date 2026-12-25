"""XML/DataSection worker. Formatting is intentionally separate from the codec."""
from __future__ import annotations
import base64
import math
import re
import struct
import xml.etree.ElementTree as ET
from .PackedSection_codec import (
    PackedSectionCodec, PackedSectionDocument, PackedNode,
    TYPE_STRING, TYPE_INT, TYPE_FLOAT, TYPE_BOOL, TYPE_BLOB,
    TYPE_ENCRYPTED_BLOB,
)


def _decode_text(data):
    if data.startswith(b"\xef\xbb\xbf"):
        return data.decode("utf-8-sig"), "utf-8", True
    try:
        return data.decode("utf-8"), "utf-8", False
    except UnicodeDecodeError:
        try:
            return data.decode("cp1252"), "cp1252", False
        except UnicodeDecodeError:
            return data.decode("latin-1"), "latin-1", False


def _scalar_text(type_id, raw):
    raw = bytes(raw)
    if type_id == TYPE_STRING:
        return raw.decode("utf-8", "replace")
    if type_id == TYPE_INT:
        formats = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
        if len(raw) not in formats:
            return "base64:" + base64.b64encode(raw).decode("ascii")
        return "0" if not raw else str(struct.unpack(formats[len(raw)], raw)[0])
    if type_id == TYPE_FLOAT:
        if len(raw) not in (4, 8, 12, 16, 48):
            return "base64:" + base64.b64encode(raw).decode("ascii")
        values = struct.unpack("<" + "f" * (len(raw) // 4), raw)
        return " ".join("%.6f" % value for value in values)
    if type_id == TYPE_BOOL:
        # BigWorld DataSection::asBool treats every non-empty payload as true.
        return "true" if raw else "false"
    if type_id in (TYPE_BLOB, TYPE_ENCRYPTED_BLOB):
        return base64.b64encode(raw).decode("ascii")
    return "base64:" + base64.b64encode(raw).decode("ascii")


def _packed_to_element(node, name, string_table):
    if node.data_type == TYPE_ENCRYPTED_BLOB and not node.raw_data:
        raise ValueError("invalid node value type 6: empty encrypted payload")
    element = ET.Element(name)
    if node.data_type == TYPE_FLOAT and len(node.raw_data) == 48:
        values = struct.unpack("<12f", node.raw_data)
        for row_index in range(4):
            row = ET.SubElement(element, "row%d" % row_index)
            row.text = " ".join(
                "%.6f" % value for value in values[row_index * 3:row_index * 3 + 3])
    elif node.data_type != 0 or node.raw_data:
        element.text = _scalar_text(node.data_type, node.raw_data)
    for child in node.children:
        child_name = string_table[child.name_index]
        if child_name == "xmlns" or child_name.startswith("xmlns:"):
            element.set(child_name, _scalar_text(child.data_type, child.raw_data))
            continue
        if child.node_kind == "section":
            child_element = _packed_to_element(child, child_name, string_table)
        elif child.data_type == TYPE_FLOAT and len(child.raw_data) == 48:
            child_element = ET.Element(child_name)
            values = struct.unpack("<12f", child.raw_data)
            for row_index in range(4):
                row = ET.SubElement(child_element, "row%d" % row_index)
                row.text = " ".join(
                    "%.6f" % value
                    for value in values[row_index * 3:row_index * 3 + 3])
        else:
            child_element = ET.Element(child_name)
            child_element.text = _scalar_text(child.data_type, child.raw_data)
        element.append(child_element)
    return element


def _format_element_tree(root):
    """Indent structural-only sections; never inject whitespace into scalar runs."""
    def visit(element, depth, inherited_preserve=False):
        space = element.attrib.get("{http://www.w3.org/XML/1998/namespace}space")
        preserve = inherited_preserve
        if space == "preserve":
            preserve = True
        elif space == "default":
            preserve = False
        children = list(element)
        if not children or preserve:
            return
        has_scalar = bool(element.text and element.text.strip())
        for child in children:
            visit(child, depth + 1, preserve)
        if has_scalar:
            for child in children:
                if child.tail and child.tail.strip():
                    raise ValueError(
                        "Text after child section is not supported by BigWorld DataSection")
                child.tail = None
            return
        indent = "\n" + "    " * (depth + 1)
        element.text = indent
        for child in children:
            if child.tail and child.tail.strip():
                raise ValueError(
                    "Text between child sections is not supported by BigWorld DataSection")
            child.tail = indent
        children[-1].tail = "\n" + "    " * depth
    visit(root, 0)
    return root


def format_xml_bytes(data):
    """Return formatted UTF-8 XML bytes; leaves leaf/scalar content unchanged."""
    text, encoding, bom = _decode_text(bytes(data))
    root = ET.fromstring(text)
    _format_element_tree(root)
    result = ET.tostring(root, encoding="utf-8", xml_declaration=False)
    return (b"\xef\xbb\xbf" if bom else b"") + result


def _infer_xml_scalar(value):
    value = value if value is not None else ""
    if value == "":
        return TYPE_STRING, b""
    if value == "true" or value == "false":
        return TYPE_BOOL, b"\x01" if value == "true" else b""
    if re.match(r"^(?:0|-?[1-9][0-9]*)$", value):
        number = int(value, 10)
        if -(1 << 63) <= number <= (1 << 63) - 1:
            if number == 0:
                return TYPE_INT, b""
            for fmt, low, high in (
                    ("<b", -128, 127), ("<h", -32768, 32767),
                    ("<i", -2147483648, 2147483647),
                    ("<q", -(1 << 63), (1 << 63) - 1)):
                if low <= number <= high:
                    return TYPE_INT, struct.pack(fmt, number)
    if value == value.strip():
        parts = value.split()
        if 1 <= len(parts) <= 4:
            try:
                values = [struct.unpack(
                    "<f", struct.pack("<f", float(part)))[0] for part in parts]
            except (ValueError, OverflowError, struct.error):
                values = []
            if values and all(math.isfinite(item) for item in values):
                canonical = " ".join("%.6f" % item for item in values)
                if value == canonical:
                    return TYPE_FLOAT, struct.pack(
                        "<" + "f" * len(values), *values)
    try:
        blob = base64.b64decode(value.encode("ascii"), validate=True)
    except (ValueError, UnicodeEncodeError):
        blob = None
    if blob is not None and base64.b64encode(blob).decode("ascii") == value:
        return TYPE_BLOB, blob
    return TYPE_STRING, value.encode("utf-8")


def _matrix_values(element):
    """Return 12 row-major floats for the BigWorld Matrix34 XML convention."""
    children = list(element)
    if len(children) != 4:
        return None
    by_name = {}
    for child in children:
        if child.tag not in ("row0", "row1", "row2", "row3"):
            return None
        if child.attrib or child.tag in by_name or list(child):
            return None
        by_name[child.tag] = child
    if len(by_name) != 4:
        return None
    values = []
    try:
        for index in range(4):
            parts = (by_name["row%d" % index].text or "").split()
            if len(parts) != 3:
                return None
            values.extend(float(part) for part in parts)
    except ValueError:
        return None
    return values


class XMLWorker:
    extension = ".xml"

    def __init__(self, codec=None):
        self.codec = codec or PackedSectionCodec()

    def detect(self, data):
        raw = bytes(data)
        if self.codec.detect(raw):
            return "packed_section"
        probe = raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw
        stripped = probe.lstrip(b" \t\r\n")
        return "xml" if stripped.startswith(b"<") else None

    def decode(self, data, *, root_name="root"):
        raw = bytes(data)
        kind = self.detect(raw)
        if kind == "packed_section":
            document = self.codec.decode(raw)
            root = _packed_to_element(document.root, root_name, document.string_table)
            _format_element_tree(root)
            rendered = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            return {
                "format": "BigWorldXML", "kind": kind,
                "text": rendered.decode("utf-8"),
                "decoded_bytes": rendered,
                "raw_base64": base64.b64encode(raw).decode("ascii"),
                "original_text": rendered.decode("utf-8"),
                "packed_metadata": document.to_dict(),
                "source_size": len(raw),
            }
        if kind != "xml":
            raise ValueError("Input is neither XML nor BigWorld PackedSection")
        text, encoding, bom = _decode_text(raw)
        import io
        for event, namespace in ET.iterparse(
                io.StringIO(text), events=("start-ns",)):
            prefix, uri = namespace
            if prefix not in ("xml", "xmlns"):
                ET.register_namespace(prefix, uri)
        root = ET.fromstring(text)
        _format_element_tree(root)
        rendered = ET.tostring(root, encoding="utf-8", xml_declaration=False)
        rendered_text = rendered.decode("utf-8")
        return {
            "format": "BigWorldXML", "kind": "xml",
            "text": rendered_text,
            "decoded_bytes": rendered,
            "original_text": rendered_text, "source_text": text, "encoding": encoding,
            "had_utf8_bom": bom,
            "raw_base64": base64.b64encode(raw).decode("ascii"),
            "source_size": len(raw),
        }

    def encode(self, document):
        if document.get("format") != "BigWorldXML":
            raise ValueError("Not a BigWorldXML worker document")
        if document.get("packed_metadata"):
            if (document.get("text") == document.get("original_text")
                    and document.get("raw_base64")):
                return base64.b64decode(
                    document["raw_base64"].encode("ascii"), validate=True)
            raise ValueError(
                "Edited PackedSection XML cannot be rebuilt losslessly from text; "
                "use the typed PackedSection sidecar or raw metadata workflow")
        original = document.get("raw_base64")
        text = document.get("text")
        if text == document.get("original_text") and original:
            return base64.b64decode(original.encode("ascii"), validate=True)
        if not isinstance(text, str):
            raise ValueError("XML text must be a string")
        payload = text.encode("utf-8")
        if document.get("had_utf8_bom"):
            payload = b"\\xef\\xbb\\xbf" + payload
        return payload

    def encode_packed_section(self, xml_data):
        """Convert XML DataSections to PackedSection through the shared codec."""
        import io

        raw = xml_data.encode("utf-8") if isinstance(xml_data, str) else bytes(xml_data)
        namespace_by_element = {}
        pending_namespaces = []
        root = None
        for event, value in ET.iterparse(
                io.BytesIO(raw),
                events=("start-ns", "start", "comment", "pi")):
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
        if root is None:
            raise ValueError("XML document has no root DataSection")

        names = []
        indexes = {}

        def add_name(name):
            if not isinstance(name, str) or "\x00" in name:
                raise ValueError("DataSection names must be strings without NUL")
            if name not in indexes:
                if len(names) >= 65536:
                    raise ValueError("PackedSection string table exceeds uint16 indices")
                indexes[name] = len(names)
                names.append(name)
            return indexes[name]

        def collect(element):
            if not isinstance(element.tag, str) or element.tag.startswith("{"):
                raise ValueError("Namespaced XML element names are not DataSection tags")
            for prefix, unused_uri in namespace_by_element.get(id(element), []):
                add_name("xmlns" if not prefix else "xmlns:" + prefix)
            for key in element.attrib:
                if key != "xmlns" and not key.startswith("xmlns:"):
                    raise ValueError("PackedSection cannot preserve XML attribute %r" % key)
                add_name(key)
            for child in list(element):
                add_name(child.tag)
                if _matrix_values(child) is None:
                    collect(child)

        collect(root)

        def build_section(element, is_root=False):
            own_text = element.text or ""
            if list(element) and not own_text.strip():
                own_text = ""
            own_type, own_raw = _infer_xml_scalar(own_text)
            children = []
            namespace_items = []
            for prefix, uri in namespace_by_element.get(id(element), []):
                namespace_items.append(("xmlns" if not prefix else "xmlns:" + prefix, uri))
            for key, value in element.attrib.items():
                if key != "xmlns" and not key.startswith("xmlns:"):
                    raise ValueError("PackedSection cannot preserve XML attribute %r" % key)
                namespace_items.append((key, value))
            for name, value in namespace_items:
                value_type, value_raw = _infer_xml_scalar(value)
                children.append(PackedNode(
                    name=name, name_index=indexes[name], node_kind="value",
                    data_type=value_type, raw_data=value_raw))
            for child in list(element):
                if child.tail and child.tail.strip():
                    raise ValueError(
                        "Text between child sections cannot be represented by DataSection")
                if not isinstance(child.tag, str) or child.tag.startswith("{"):
                    raise ValueError("Namespaced XML element names are not DataSection tags")
                has_namespaces = bool(namespace_by_element.get(id(child))) or any(
                    key == "xmlns" or key.startswith("xmlns:")
                    for key in child.attrib)
                matrix = _matrix_values(child)
                if matrix is not None and not has_namespaces and not child.attrib:
                    child_node = PackedNode(
                        name=child.tag, name_index=indexes[child.tag],
                        node_kind="value", data_type=TYPE_FLOAT,
                        raw_data=struct.pack("<12f", *matrix))
                elif list(child) or has_namespaces:
                    child_node = build_section(child)
                    child_node.name = child.tag
                    child_node.name_index = indexes[child.tag]
                else:
                    if child.attrib:
                        raise ValueError("PackedSection cannot preserve ordinary XML attributes")
                    value_type, value_raw = _infer_xml_scalar(child.text or "")
                    child_node = PackedNode(
                        name=child.tag, name_index=indexes[child.tag],
                        node_kind="value", data_type=value_type,
                        raw_data=value_raw)
                children.append(child_node)
            return PackedNode(
                node_kind="section", data_type=own_type, raw_data=own_raw,
                children=children)

        document = PackedSectionDocument(
            version=0, string_table=names, root=build_section(root))
        return self.codec.encode(document, mode="canonical")

    def format(self, data):
        if self.codec.detect(data):
            return self.decode(data)["decoded_bytes"]
        return format_xml_bytes(data)

    def validate(self, data):
        try:
            self.decode(data)
            return {"valid": True, "error": None}
        except Exception as exc:
            return {"valid": False, "error": "%s: %s" % (type(exc).__name__, exc)}
