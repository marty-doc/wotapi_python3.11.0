"""Conservative, lossless inspector for WoT Havok TAG0 resources.

This worker validates the outer TAG0 container and exposes only header facts
that can be read unambiguously. It does not claim to decode Havok object graphs
or collision shapes. Unknown payload bytes are retained exactly.
"""
from __future__ import annotations

import base64
import hashlib
import re


class HavokFormatError(ValueError):
    """Raised when a resource does not contain a recognizable Havok TAG0 file."""


class HavokWorker:
    extension = ".havok"
    TAG0 = b"TAG0"
    DATA = b"DATA"
    MAX_HEADER_SCAN = 256

    def detect(self, data):
        raw = bytes(data)
        return raw.find(self.TAG0, 0, min(len(raw), self.MAX_HEADER_SCAN)) >= 0

    def decode(self, data):
        raw = bytes(data)
        if len(raw) < 12:
            raise HavokFormatError("Havok resource is too short")
        tag0_offset = raw.find(
            self.TAG0, 0, min(len(raw), self.MAX_HEADER_SCAN))
        if tag0_offset < 0:
            raise HavokFormatError("TAG0 signature not found in the file header")
        data_offset = raw.find(self.DATA, tag0_offset + 4)
        if data_offset < 0:
            raise HavokFormatError("TAG0 resource has no DATA section marker")

        sdk_offset = raw.find(
            b"SDKV", tag0_offset + 4,
            min(len(raw), tag0_offset + self.MAX_HEADER_SCAN))
        sdk_version = None
        if sdk_offset >= 0:
            match = re.match(rb"SDKV([0-9]{8})", raw[sdk_offset:])
            if match:
                sdk_version = match.group(1).decode("ascii")

        prefix = raw[:tag0_offset]
        return {
            "format": "HavokTAG0",
            "resource_extension": self.extension,
            "tag0_offset": tag0_offset,
            "data_marker_offset": data_offset,
            "sdk_version": sdk_version,
            "prefix_hex": prefix.hex(),
            "source_size": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "raw_base64": base64.b64encode(raw).decode("ascii"),
            "decoded_scope": "outer_header_only",
            "collision_objects_decoded": False,
        }

    def encode(self, document):
        if not isinstance(document, dict) or document.get("format") != "HavokTAG0":
            raise HavokFormatError("Unsupported Havok worker document")
        if document.get("resource_extension") != self.extension:
            raise HavokFormatError("Havok sidecar belongs to another extension")
        encoded = document.get("raw_base64")
        if not isinstance(encoded, str):
            raise HavokFormatError("Lossless Havok source payload is missing")
        try:
            raw = base64.b64decode(encoded.encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise HavokFormatError("Invalid Havok base64 payload: %s" % exc) from exc
        digest = hashlib.sha256(raw).hexdigest()
        if digest != document.get("sha256"):
            raise HavokFormatError(
                "Havok payload was changed; structured encoding is not implemented")
        # Re-validate the exact bytes before returning them.
        self.decode(raw)
        return raw

    def validate(self, data):
        try:
            document = self.decode(data)
            return {
                "valid": True,
                "error": None,
                "sdk_version": document["sdk_version"],
                "source_size": document["source_size"],
            }
        except Exception as exc:
            return {
                "valid": False,
                "error": "%s: %s" % (type(exc).__name__, exc),
            }


def decode(data):
    return HavokWorker().decode(data)


def encode(document):
    return HavokWorker().encode(document)


def validate(data):
    return HavokWorker().validate(data)


__all__ = [
    "HavokFormatError", "HavokWorker", "decode", "encode", "validate",
]
