"""XML/DataSection worker. Formatting is intentionally separate from the codec."""
from __future__ import annotations
import base64
import struct
import xml.etree.ElementTree as ET
from .PackedSection_codec import (
    PackedSectionCodec, PackedSectionDocument, TYPE_STRING, TYPE_INT,
    TYPE_FLOAT, TYPE_BOOL, TYPE_BLOB, TYPE_ENCRYPTED_BLOB,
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
    if type_id == TYPE_STRING:
        return raw.decode("utf-8", "replace")
    if type_id == TYPE_INT:
        formats = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
        if len(raw) not in formats:
            return "base64:" + base64.b64encode(raw).decode("ascii")
        return "0" if not raw else str(struct.unpack(formats[len(raw)], raw)[0])
    if type_id == TYPE_FLOAT:
        if not raw or len(raw) % 4:
            return "base64:" + base64.b64encode(raw).decode("ascii")
        values = struct.unpack("<" + "f" * (len(raw) // 4), raw)
        return " ".join("%.9g" % value for value in values)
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
    if node.data_type != 0 or node.raw_data:
        element.text = _scalar_text(node.data_type, node.raw_data)
    for child in node.children:
        child_name = string_table[child.name_index]
        if child_name == "xmlns" or child_name.startswith("xmlns:"):
            element.set(child_name, _scalar_text(child.data_type, child.raw_data))
            continue
        if child.node_kind == "section":
            child_element = _packed_to_element(child, child_name, string_table)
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


class XMLWorker:
    extension = ".xml"

    def __init__(self, codec=None):
        self.codec = codec or PackedSectionCodec()

    def detect(self, data):
        raw = bytes(data)
        if self.codec.detect(raw):
            return "packed_section"
        stripped = raw.lstrip(b" \t\r\n")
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
            packed_doc = PackedSectionDocument.from_dict(document["packed_metadata"])
            return self.codec.encode(packed_doc, mode="preserve")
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
