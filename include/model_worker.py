"""BigWorld .model resource Worker.

The extension selects model-specific presentation only. Actual encoding is
detected from the resource bytes, so XML models and PackedSection models are
handled separately.
"""
from __future__ import annotations
import base64
import xml.etree.ElementTree as ET
from .PackedSection_codec import PackedSectionCodec
from .packed_section_worker_support import (
    to_legacy_typed_document, encode_legacy_typed_document,
)
from .xml_worker import XMLWorker
from .model_semantics import analyze_model_document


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
