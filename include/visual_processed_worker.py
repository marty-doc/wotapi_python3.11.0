"""BigWorld .visual_processed resource Worker."""
from __future__ import annotations
from .PackedSection_codec import PackedSectionCodec
from .packed_section_worker_support import (
    to_legacy_typed_document, encode_legacy_typed_document,
)
from .xml_worker import XMLWorker
from .model_semantics import analyze_visual_processed_document


class VisualProcessedWorker:
    extension = ".visual_processed"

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
            document["semantic"] = analyze_visual_processed_document(document)
            # Provide a human-readable DataSection view without discarding the
            # original typed values or their exact binary representations.
            try:
                projection = self.xml_worker.decode(
                    raw, root_name="visual_processed")
                document["readable_format"] = "xml"
                document["readable_text"] = projection["text"]
            except (ValueError, UnicodeError) as exc:
                # Do not make XML projection a prerequisite for lossless
                # access to otherwise valid PackedSection binary data.
                document["readable_format"] = None
                document["readable_text"] = None
                document["readable_error"] = "%s: %s" % (
                    type(exc).__name__, exc)
            return document
        if kind == "xml":
            result = self.xml_worker.decode(raw, root_name="visual_processed")
            return {
                "format": "BigWorldVisualProcessedXML",
                "resource_extension": self.extension,
                "text": result["text"],
                "original_text": result["text"],
                "raw_base64": result["raw_base64"],
                "had_utf8_bom": result.get("had_utf8_bom", False),
                "source_size": len(raw),
                "xml_valid": True,
            }
        raise ValueError(".visual_processed content is neither XML nor PackedSection")

    def encode(self, document):
        if document.get("format") == "BigWorldPackedSection":
            if document.get("resource_extension") != self.extension:
                raise ValueError("PackedSection sidecar belongs to another extension")
            return encode_legacy_typed_document(document, self.codec)
        if document.get("format") == "BigWorldVisualProcessedXML":
            import base64
            text = document.get("text")
            if text == document.get("original_text") and document.get("raw_base64"):
                return base64.b64decode(document["raw_base64"].encode("ascii"), validate=True)
            if not isinstance(text, str):
                raise ValueError("visual_processed XML text must be a string")
            import xml.etree.ElementTree as ET
            ET.fromstring(text)
            payload = text.encode("utf-8")
            if document.get("had_utf8_bom"):
                payload = b"\xef\xbb\xbf" + payload
            return payload
        raise ValueError("Unsupported .visual_processed worker document")

    def validate(self, data):
        try:
            self.decode(data)
            return {"valid": True, "error": None}
        except Exception as exc:
            return {"valid": False, "error": "%s: %s" % (type(exc).__name__, exc)}
