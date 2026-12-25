"""BigWorld .visual resource Worker.

Most .visual resources are XML DataSections. Detection remains content-based:
a PackedSection stream is handled by the shared codec if encountered.
"""
from __future__ import annotations
import base64
from .PackedSection_codec import PackedSectionCodec
from .packed_section_worker_support import (
    to_legacy_typed_document, encode_legacy_typed_document,
)
from .xml_worker import XMLWorker, _decode_text


class VisualWorker:
    extension = ".visual"

    def __init__(self, codec=None):
        self.codec = codec or PackedSectionCodec()
        self.xml_worker = XMLWorker(self.codec)

    def detect(self, data):
        raw = bytes(data)
        if self.codec.detect(raw):
            return "packed_section"
        if raw.startswith(b"\xef\xbb\xbf"):
            raw = raw[3:]
        if raw.lstrip(b" \t\r\n").startswith(b"<"):
            return "xml"
        return "text"

    def decode(self, data):
        raw = bytes(data)
        kind = self.detect(raw)
        if kind == "packed_section":
            return to_legacy_typed_document(raw, self.extension, self.codec)
        text, encoding, bom = _decode_text(raw)
        result = {
            "format": "BigWorldVisualText",
            "encoding": encoding,
            "had_utf8_bom": bom,
            "text": text,
            "original_text": text,
            "raw_base64": base64.b64encode(raw).decode("ascii"),
            "source_size": len(raw),
            "xml_valid": False,
            "content_kind": kind,
        }
        if kind == "xml":
            import xml.etree.ElementTree as ET
            root = ET.fromstring(text)
            result["xml_valid"] = True
            result["root_tag"] = root.tag
        return result

    def encode(self, document):
        if document.get("format") == "BigWorldPackedSection":
            if document.get("resource_extension") != self.extension:
                raise ValueError("PackedSection sidecar belongs to another extension")
            return encode_legacy_typed_document(document, self.codec)
        if document.get("format") != "BigWorldVisualText":
            raise ValueError("Not a BigWorldVisualText document")
        text = document.get("text")
        if not isinstance(text, str):
            raise ValueError(".visual text must be a string")
        original = document.get("raw_base64")
        if text == document.get("original_text") and original:
            return base64.b64decode(original.encode("ascii"), validate=True)
        encoding = document.get("encoding", "utf-8")
        payload = text.encode(encoding)
        if document.get("had_utf8_bom") and encoding == "utf-8":
            payload = b"\xef\xbb\xbf" + payload
        return payload

    def validate(self, data):
        try:
            self.decode(data)
            return {"valid": True, "error": None}
        except Exception as exc:
            return {"valid": False, "error": "%s: %s" % (type(exc).__name__, exc)}
