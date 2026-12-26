"""Standalone, lossless BigWorld PackedSection binary codec.

No WoT, GUI, filesystem, or Worker dependencies. Child key positions are
signed int16 values; the adjacent end-position/type descriptor is a uint32
bit field. The two supported logical record layouts are <hI and <Ih.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import base64
import hashlib
import mmap
import os
import struct
from typing import Iterable, Optional

MAGIC = 0x62A14E45
MAGIC_BYTES = struct.pack("<I", MAGIC)
VERSION_0 = 0
DESCRIPTOR_LENGTH_MASK = 0x0FFFFFFF
TYPE_DATA_SECTION, TYPE_STRING, TYPE_INT, TYPE_FLOAT = 0, 1, 2, 3
TYPE_BOOL, TYPE_BLOB, TYPE_ENCRYPTED_BLOB, TYPE_ERROR = 4, 5, 6, 7
DEFAULT_MAX_DEPTH = 256
DEFAULT_MAX_NODES = 1_000_000
DEFAULT_MAX_STRING_TABLE_BYTES = 64 * 1024 * 1024
MAX_CHILDREN = 32767
MAX_KEY_INDEX = 32767
MAX_CHILDREN_U16 = 65535
MAX_KEY_INDEX_U16 = 65535
MAX_STRING_TABLE_ENTRIES = 65536
ZERO_COPY_MIN_BYTES = 256

_HEADER = struct.Struct("<hI")
_RECORD_HI = struct.Struct("<hI")
_RECORD_IH = struct.Struct("<Ih")


@dataclass(frozen=True)
class PackedSectionProfile:
    """Versioned wire conventions for a known PackedSection engine family."""

    name: str
    record_layout: str
    child_count_signed: bool
    key_index_signed: bool
    encryption_key: Optional[int] = None

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("Profile name must be a non-empty string")
        if self.record_layout not in ("HI", "IH"):
            raise ValueError("Profile record_layout must be HI or IH")
        if not isinstance(self.child_count_signed, bool):
            raise TypeError("child_count_signed must be bool")
        if not isinstance(self.key_index_signed, bool):
            raise TypeError("key_index_signed must be bool")
        if self.encryption_key is not None:
            if (not isinstance(self.encryption_key, int)
                    or isinstance(self.encryption_key, bool)
                    or not 0 <= self.encryption_key <= 255):
                raise ValueError("Profile encryption_key must be a byte")

    @property
    def max_children(self):
        return MAX_CHILDREN if self.child_count_signed else MAX_CHILDREN_U16

    @property
    def max_key_index(self):
        return MAX_KEY_INDEX if self.key_index_signed else MAX_KEY_INDEX_U16


# C++ stores each ChildRecord as DataPos+KeyPos, but the on-disk
# stream is logically HI because DataPos is shifted one record forward.
BIGWORLD_2_0_1_PROFILE = PackedSectionProfile(
    "bigworld_2_0_1", "HI", True, True, 0x9C)
BIGWORLD_2_0_1_SHIPPED_PROFILE = PackedSectionProfile(
    "bigworld_2_0_1_shipped", "HI", True, True, 0xC9)
WOT_CLIENT_PROFILE = PackedSectionProfile(
    "wot_client", "HI", True, True)
WOT_14_4_1_PROFILE = PackedSectionProfile(
    "wot_14_4_1", "HI", True, True, 0xC9)
WOT_U16_COMPAT_PROFILE = PackedSectionProfile(
    "wot_u16_compat", "HI", False, False)
LEGACY_IH_COMPAT_PROFILE = PackedSectionProfile(
    "legacy_ih_compat", "IH", True, True)
PACKED_SECTION_PROFILES = {
    profile.name: profile for profile in (
        BIGWORLD_2_0_1_PROFILE,
        BIGWORLD_2_0_1_SHIPPED_PROFILE,
        WOT_CLIENT_PROFILE,
        WOT_14_4_1_PROFILE,
        WOT_U16_COMPAT_PROFILE,
        LEGACY_IH_COMPAT_PROFILE,
    )
}


def get_profile(profile):
    """Resolve a built-in profile name or return a supplied profile object."""
    if profile is None:
        return None
    if isinstance(profile, PackedSectionProfile):
        registered = PACKED_SECTION_PROFILES.get(profile.name)
        if registered != profile:
            raise ValueError(
                "Custom PackedSection profiles must be registered by name")
        return registered
    try:
        return PACKED_SECTION_PROFILES[profile]
    except (KeyError, TypeError):
        raise ValueError("Unknown PackedSection profile: %r" % (profile,))


def _header_struct(profile):
    if profile is None or profile.child_count_signed:
        return _HEADER
    return struct.Struct("<HI")


def _record_struct(layout, profile):
    signed = profile is None or profile.key_index_signed
    key_code = "h" if signed else "H"
    if layout == "HI":
        return struct.Struct("<" + key_code + "I")
    return struct.Struct("<I" + key_code)


def _profile_limits(profile):
    if profile is None:
        return MAX_CHILDREN, MAX_KEY_INDEX
    return profile.max_children, profile.max_key_index


def _decode_table_name(raw):
    """Decode display text while retaining every non-UTF-8 byte reversibly."""
    return raw.decode("utf-8", "surrogateescape")


def _encode_table_name(name):
    """Encode UTF-8 names and round-trip undecodable source bytes."""
    return name.encode("utf-8", "surrogateescape")


class PackedSectionError(ValueError):
    """Base error for PackedSection operations."""


class PackedSectionFormatError(PackedSectionError):
    """Malformed or structurally invalid PackedSection data."""


class PackedSectionVersionError(PackedSectionError):
    """Unsupported PackedSection version."""


@dataclass
class PackedNode:
    name: Optional[str] = None
    name_index: Optional[int] = None
    node_kind: str = "section"
    data_type: int = TYPE_DATA_SECTION
    raw_data: bytes | memoryview = b""
    children: list["PackedNode"] = field(default_factory=list)
    source_offset: Optional[int] = None
    source_end: Optional[int] = None

    @property
    def is_section(self):
        return self.node_kind == "section"

    @property
    def is_matrix34(self):
        return self.data_type == TYPE_FLOAT and len(self.raw_data) == 48

    def matrix34_rows(self):
        if not self.is_matrix34:
            raise PackedSectionFormatError("Node is not a Matrix34 value")
        return decode_matrix34(self.raw_data)

    def as_string(self, *, blob_format="base64"):
        if self.data_type == TYPE_DATA_SECTION:
            return ""
        return scalar_to_text(
            self.data_type, self.raw_data, blob_format=blob_format)

    def as_bool(self, default=False):
        if self.data_type == TYPE_BOOL:
            return bool(self.raw_data)
        value = self.as_string().strip().lower()
        if value in ("true", "1"):
            return True
        if value in ("false", "0"):
            return False
        return default

    def as_int64(self, default=0):
        if self.data_type == TYPE_INT:
            try:
                return decode_scalar(TYPE_INT, self.raw_data)
            except PackedSectionFormatError:
                return default
        try:
            return int(self.as_string().strip(), 10)
        except ValueError:
            return default

    def as_int(self, default=0):
        value = self.as_int64(default)
        return ((value + (1 << 31)) & 0xFFFFFFFF) - (1 << 31)

    def as_uint(self, default=0):
        if self.data_type == TYPE_INT:
            try:
                return decode_integer_cast(self.raw_data, bits=32)
            except PackedSectionFormatError:
                return default
        try:
            return int(self.as_string().strip(), 10) & 0xFFFFFFFF
        except ValueError:
            return default

    def as_float(self, default=0.0):
        if self.data_type == TYPE_FLOAT:
            if len(self.raw_data) == 0:
                return 0.0
            if len(self.raw_data) == 4:
                return struct.unpack("<f", self.raw_data)[0]
        if self.data_type == TYPE_INT:
            return float(self.as_int(default))
        try:
            return float(self.as_string().strip().split()[0])
        except (ValueError, IndexError):
            return default

    def _as_vector(self, count, default):
        if self.data_type == TYPE_FLOAT and len(self.raw_data) == count * 4:
            return struct.unpack("<" + "f" * count, self.raw_data)
        try:
            values = tuple(float(part) for part in self.as_string().split())
        except ValueError:
            return tuple(default)
        return values[:count] if len(values) >= count else tuple(default)

    def as_vector2(self, default=(0.0, 0.0)):
        return self._as_vector(2, default)

    def as_vector3(self, default=(0.0, 0.0, 0.0)):
        return self._as_vector(3, default)

    def as_vector4(self, default=(0.0, 0.0, 0.0, 0.0)):
        return self._as_vector(4, default)

    def _strict_float_values(self, count):
        if self.data_type == TYPE_FLOAT and len(self.raw_data) == count * 4:
            return struct.unpack("<" + "f" * count, self.raw_data)
        parts = self.as_string().split()
        if len(parts) != count:
            return None
        try:
            return tuple(float(part) for part in parts)
        except ValueError:
            return None

    @property
    def is_matrix34_section(self):
        if not self.is_section or len(self.children) != 4:
            return False
        return all(
            (child := self.find_child("row%d" % index)) is not None
            and child._strict_float_values(3) is not None
            for index in range(4))

    def to_matrix34_value(self):
        if self.is_matrix34:
            return self
        if not self.is_matrix34_section:
            raise PackedSectionFormatError(
                "Section does not contain four valid Matrix34 rows")
        rows = tuple(
            self.find_child("row%d" % index)._strict_float_values(3)
            for index in range(4))
        return PackedNode(
            name=self.name, name_index=self.name_index, node_kind="value",
            data_type=TYPE_FLOAT, raw_data=encode_matrix34(rows))

    def as_matrix34(self, default=None):
        if default is None:
            default = (
                (1.0, 0.0, 0.0, 0.0),
                (0.0, 1.0, 0.0, 0.0),
                (0.0, 0.0, 1.0, 0.0),
                (0.0, 0.0, 0.0, 1.0),
            )
        if self.is_matrix34:
            rows = self.matrix34_rows()
        elif self.is_matrix34_section:
            rows = tuple(
                self.find_child("row%d" % index)._strict_float_values(3)
                for index in range(4))
        else:
            rows = []
            for index in range(4):
                child = self.find_child("row%d" % index)
                vector = (child.as_vector3(default[index][:3])
                          if child is not None else default[index][:3])
                rows.append(vector)
        return tuple(
            (row[0], row[1], row[2], default[index][3])
            for index, row in enumerate(rows))

    def as_blob(self, default=b""):
        if self.data_type == TYPE_BLOB:
            return bytes(self.raw_data)
        if self.data_type == TYPE_STRING and not self.raw_data:
            return b""
        if self.data_type in (TYPE_INT, TYPE_BOOL):
            try:
                return base64.b64decode(
                    self.as_string().encode("ascii"), validate=True)
            except (ValueError, UnicodeEncodeError):
                return bytes(default)
        return bytes(default)

    def count_children(self):
        if self.is_matrix34:
            return 4
        return len(self.children)

    def open_child(self, index):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("child index must be an integer")
        if index < 0:
            return None
        if self.is_matrix34:
            if index >= 4:
                return None
            start = index * 12
            raw = memoryview(self.raw_data)[start:start + 12]
            return PackedNode(
                name="row%d" % index, node_kind="value",
                data_type=TYPE_FLOAT, raw_data=raw)
        return self.children[index] if index < len(self.children) else None

    def add_child(self, child):
        if not isinstance(child, PackedNode):
            raise TypeError("child must be PackedNode")
        if self.is_matrix34:
            raise ValueError("Matrix34 rows are virtual and cannot be appended")
        self.children.append(child)
        return child

    def find_children(self, name):
        if self.is_matrix34 and name in ("row0", "row1", "row2", "row3"):
            index = int(name[-1])
            return [self.open_child(index)]
        return [child for child in self.children if child.name == name]

    def find_child(self, name, occurrence=0):
        matches = self.find_children(name)
        if not isinstance(occurrence, int) or isinstance(occurrence, bool):
            raise TypeError("occurrence must be an integer")
        if occurrence < 0:
            raise ValueError("occurrence must not be negative")
        return matches[occurrence] if occurrence < len(matches) else None


@dataclass
class PackedSectionDocument:
    version: int
    string_table: list[str]
    root: PackedNode
    record_layout: str = "HI"
    trailing_data: bytes | memoryview = b""
    original_bytes: Optional[bytes | memoryview] = None
    source_size: int = 0
    warnings: list[str] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)
    profile_name: Optional[str] = None
    source_owner: object = field(default=None, repr=False, compare=False)

    @property
    def is_memory_mapped(self):
        return self.source_owner is not None

    def find(self, path: Iterable[str]):
        current = [self.root]
        for part in path:
            current = [child for node in current
                       for child in node.find_children(part)]
        return current

    def materialize(self):
        """Copy mapped payload views into owned bytes while preserving the tree."""
        def visit(node):
            if isinstance(node.raw_data, memoryview):
                node.raw_data = bytes(node.raw_data)
            for child in node.children:
                visit(child)

        visit(self.root)
        if isinstance(self.trailing_data, memoryview):
            self.trailing_data = bytes(self.trailing_data)
        if isinstance(self.original_bytes, memoryview):
            self.original_bytes = bytes(self.original_bytes)
        original = self.metadata.get("original_tree")
        if original is not None:
            def materialize_signature(node_signature):
                return (
                    node_signature[0], node_signature[1],
                    node_signature[2], node_signature[3],
                    bytes(node_signature[4]),
                    tuple(materialize_signature(child)
                          for child in node_signature[5]))
            self.metadata["original_tree"] = (
                original[0], materialize_signature(original[1]),
                original[2], original[3], bytes(original[4]), original[5])
        return self

    def close(self):
        """Materialize mapped data and close its mapping when no views remain."""
        self.materialize()
        owner = self.source_owner
        if owner is None:
            return True
        try:
            owner.close()
        except BufferError:
            return False
        self.source_owner = None
        return True

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def to_dict(self):
        def item(node):
            return {
                "name": node.name, "name_index": node.name_index,
                "node_kind": node.node_kind, "type": node.data_type,
                "data_b64": base64.b64encode(node.raw_data).decode("ascii"),
                "children": [item(child) for child in node.children],
            }
        return {
            "format": "BigWorld PackedSection raw metadata",
            "version": self.version, "record_layout": self.record_layout,
            "string_table": list(self.string_table), "root": item(self.root),
            "trailing_b64": base64.b64encode(self.trailing_data).decode("ascii"),
            "source_size": self.source_size,
            "node_count": self.metadata.get("node_count"),
            "profile": self.profile_name,
        }

    @classmethod
    def from_dict(cls, value):
        if value.get("format") != "BigWorld PackedSection raw metadata":
            raise PackedSectionFormatError("Unsupported document format")

        def raw(text):
            try:
                return base64.b64decode(text.encode("ascii"), validate=True)
            except (AttributeError, UnicodeEncodeError, ValueError) as exc:
                raise PackedSectionFormatError("Invalid base64 payload: %s" % exc)

        def build(obj):
            kind = obj.get("node_kind", "section")
            if kind not in ("section", "value"):
                raise PackedSectionFormatError("Invalid node kind")
            return PackedNode(
                name=obj.get("name"), name_index=obj.get("name_index"),
                node_kind=kind, data_type=obj.get("type", 0),
                raw_data=raw(obj.get("data_b64", "")),
                children=[build(child) for child in obj.get("children", [])])
        return cls(
            version=value.get("version"),
            string_table=list(value.get("string_table", [])),
            root=build(value.get("root", {})),
            record_layout=value.get("record_layout", "HI"),
            trailing_data=raw(value.get("trailing_b64", "")),
            source_size=int(value.get("source_size", 0) or 0),
            profile_name=value.get("profile"))


def decode_scalar(type_id, raw_data):
    """Decode a known scalar payload without changing its original bytes.

    Encrypted blobs, error payloads, and unknown type IDs remain opaque bytes.
    BigWorld BOOL follows DataSection::asBool: any non-empty payload is true.
    """
    raw = bytes(raw_data)
    if type_id == TYPE_STRING:
        return raw.decode("utf-8", "surrogateescape")
    if type_id == TYPE_INT:
        formats = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
        if len(raw) not in formats:
            raise PackedSectionFormatError(
                "Invalid INT payload length %d" % len(raw))
        return 0 if not raw else struct.unpack(formats[len(raw)], raw)[0]
    if type_id == TYPE_FLOAT:
        if len(raw) not in (0, 4, 8, 12, 16, 48):
            raise PackedSectionFormatError(
                "Invalid FLOAT payload length %d" % len(raw))
        if not raw:
            return (0.0,)
        return struct.unpack("<" + "f" * (len(raw) // 4), raw)
    if type_id == TYPE_BOOL:
        return bool(raw)
    # BLOB, ENCRYPTED_BLOB, ERROR, and unknown types stay byte-exact.
    return raw


def encode_scalar(type_id, value):
    """Encode a scalar using conservative BigWorld canonical representations.

    TYPE_ENCRYPTED_BLOB is deliberately opaque: callers may preserve bytes but
    this helper never guesses a client encryption key or transforms payloads.
    """
    if type_id == TYPE_STRING:
        if isinstance(value, str):
            return value.encode("utf-8", "surrogateescape")
        if isinstance(value, (bytes, bytearray, memoryview)):
            return bytes(value)
        raise TypeError("STRING value must be str or bytes-like")
    if type_id == TYPE_INT:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("INT value must be an integer")
        if value == 0:
            return b""
        for fmt, low, high in (
                ("<b", -128, 127), ("<h", -32768, 32767),
                ("<i", -(1 << 31), (1 << 31) - 1),
                ("<q", -(1 << 63), (1 << 63) - 1)):
            if low <= value <= high:
                return struct.pack(fmt, value)
        raise PackedSectionFormatError("INT value is outside signed 64-bit range")
    if type_id == TYPE_FLOAT:
        values = (value,) if isinstance(value, (int, float)) else tuple(value)
        if len(values) not in (1, 2, 3, 4, 12):
            raise PackedSectionFormatError(
                "FLOAT requires 1, 2, 3, 4, or 12 components")
        try:
            return struct.pack("<" + "f" * len(values), *values)
        except (OverflowError, struct.error, TypeError) as exc:
            raise PackedSectionFormatError("Invalid FLOAT value: %s" % exc)
    if type_id == TYPE_BOOL:
        if not isinstance(value, bool):
            raise TypeError("BOOL value must be bool")
        return b"\x01" if value else b""
    if type_id in (TYPE_BLOB, TYPE_ENCRYPTED_BLOB, TYPE_ERROR) or type_id > TYPE_ERROR:
        if not isinstance(value, (bytes, bytearray, memoryview)):
            raise TypeError("Opaque scalar value must be bytes-like")
        return bytes(value)
    raise PackedSectionFormatError("DATA_SECTION is not a scalar type")


def decode_integer_cast(raw_data, *, bits=32, signed=False):
    """Interpret TYPE_INT as a requested C++ integer return type.

    BigWorld reads signed compact integers first, then casts to the requested
    unsigned type. For example, byte 0xFF becomes 0xFFFFFFFF for asUInt().
    """
    if bits not in (8, 16, 32, 64):
        raise ValueError("bits must be 8, 16, 32, or 64")
    value = decode_scalar(TYPE_INT, raw_data)
    if signed:
        low, high = -(1 << (bits - 1)), (1 << (bits - 1)) - 1
        if not low <= value <= high:
            raise PackedSectionFormatError(
                "Integer does not fit requested signed width")
        return value
    return value & ((1 << bits) - 1)


def decode_matrix34(raw_data):
    """Return the four row3 vectors represented by a 48-byte FLOAT payload."""
    values = decode_scalar(TYPE_FLOAT, raw_data)
    if len(values) != 12:
        raise PackedSectionFormatError("Matrix34 requires exactly 48 bytes")
    return tuple(tuple(values[i:i + 3]) for i in range(0, 12, 3))


def encode_matrix34(rows):
    """Encode four rows of three float32 components as Matrix34."""
    try:
        rows = tuple(tuple(row) for row in rows)
    except TypeError as exc:
        raise PackedSectionFormatError("Matrix34 must contain four 3D rows") from exc
    if len(rows) != 4 or any(len(row) != 3 for row in rows):
        raise PackedSectionFormatError("Matrix34 must contain four 3D rows")
    values = tuple(component for row in rows for component in row)
    return encode_scalar(TYPE_FLOAT, values)


def decrypt_encrypted_blob(raw_data, *, profile=None, key=None):
    """Decode a TYPE_ENCRYPTED_BLOB payload with an explicit engine profile/key."""
    raw = bytes(raw_data)
    if not raw:
        raise PackedSectionFormatError("Encrypted blob has no marker byte")
    selected = get_profile(profile)
    if key is None:
        key = selected.encryption_key if selected is not None else None
    if key is None or not isinstance(key, int) or isinstance(key, bool):
        raise ValueError("An explicit encryption key or keyed profile is required")
    if not 0 <= key <= 255:
        raise ValueError("Encryption key must be a byte")
    marker, payload = raw[0], raw[1:]
    if marker == 0:
        return payload
    if marker == 1:
        return bytes(value ^ key for value in payload)
    raise PackedSectionFormatError(
        "Invalid encrypted blob marker 0x%02X" % marker)


def encrypt_encrypted_blob(raw_data, *, profile=None, key=None):
    """Encode a TYPE_ENCRYPTED_BLOB payload using an explicit engine profile/key."""
    raw = bytes(raw_data)
    selected = get_profile(profile)
    if key is None:
        key = selected.encryption_key if selected is not None else None
    if key is None or not isinstance(key, int) or isinstance(key, bool):
        raise ValueError("An explicit encryption key or keyed profile is required")
    if not 0 <= key <= 255:
        raise ValueError("Encryption key must be a byte")
    return b"\x01" + bytes(value ^ key for value in raw)


def scalar_to_text(type_id, raw_data, *, blob_format="base64"):
    """Project a scalar to text without changing its underlying payload.

    TYPE_BLOB defaults to the engine's Base64 asString() form. Hex is useful
    for lossless diagnostic XML where binary values should remain visibly raw.
    """
    raw = bytes(raw_data)
    if type_id == TYPE_STRING:
        return raw.decode("utf-8", "surrogateescape")
    if type_id == TYPE_INT:
        return str(decode_scalar(TYPE_INT, raw))
    if type_id == TYPE_FLOAT:
        if not raw:
            return ""
        values = decode_scalar(TYPE_FLOAT, raw)
        if len(values) == 12:
            return ""
        return " ".join("%.6f" % value for value in values)
    if type_id == TYPE_BOOL:
        return "true" if raw else "false"
    if type_id == TYPE_BLOB:
        if blob_format == "base64":
            return base64.b64encode(raw).decode("ascii")
        if blob_format == "hex":
            return "0x" + raw.hex()
        raise ValueError("blob_format must be 'base64' or 'hex'")
    if type_id in (TYPE_ENCRYPTED_BLOB, TYPE_ERROR) or type_id > TYPE_ERROR:
        return base64.b64encode(raw).decode("ascii")
    raise PackedSectionFormatError("DATA_SECTION has no scalar text value")


def scalar_from_text(type_id, text, *, blob_format="base64"):
    """Encode an edited scalar text value using an explicit presentation."""
    if not isinstance(text, str):
        raise TypeError("Scalar text must be str")
    if type_id == TYPE_STRING:
        return encode_scalar(TYPE_STRING, text)
    if type_id == TYPE_INT:
        try:
            return encode_scalar(TYPE_INT, int(text, 10))
        except ValueError as exc:
            raise PackedSectionFormatError("Invalid INT text") from exc
    if type_id == TYPE_FLOAT:
        if not text.strip():
            return b""
        try:
            values = tuple(float(part) for part in text.split())
        except ValueError as exc:
            raise PackedSectionFormatError("Invalid FLOAT text") from exc
        return encode_scalar(TYPE_FLOAT, values)
    if type_id == TYPE_BOOL:
        value = text.strip().lower()
        if value not in ("true", "false", "1", "0"):
            raise PackedSectionFormatError("Invalid BOOL text")
        return encode_scalar(TYPE_BOOL, value in ("true", "1"))
    if type_id == TYPE_BLOB:
        try:
            if blob_format == "base64":
                return base64.b64decode(text.encode("ascii"), validate=True)
            if blob_format == "hex":
                value = text[2:] if text.lower().startswith("0x") else text
                return bytes.fromhex(value)
        except (ValueError, UnicodeEncodeError) as exc:
            raise PackedSectionFormatError("Invalid BLOB text") from exc
        raise ValueError("blob_format must be 'base64' or 'hex'")
    if type_id == TYPE_ENCRYPTED_BLOB:
        raise PackedSectionFormatError(
            "Encrypted blobs require the explicit encrypt_encrypted_blob helper")
    raise PackedSectionFormatError("Unsupported scalar type for text encoding")


def infer_scalar_from_text(text, *, float_formatter=None):
    """Conservatively infer a BigWorld scalar type from XML-style text.

    Float inference is opt-in because BigWorld accepts it only when the
    engine's own DataSection formatter reproduces the original text exactly.
    Pass that formatter as float_formatter(values) to enable it.
    Returns (type_id, raw_payload).
    """
    if not isinstance(text, str):
        raise TypeError("Scalar text must be str")
    if text == "":
        return TYPE_STRING, b""
    if text == "true":
        return TYPE_BOOL, b"\x01"
    if text == "false":
        return TYPE_BOOL, b""

    try:
        integer = int(text, 10)
    except ValueError:
        integer = None
    if integer is not None and str(integer) == text:
        if -(1 << 63) <= integer <= (1 << 63) - 1:
            return TYPE_INT, encode_scalar(TYPE_INT, integer)
        return TYPE_STRING, text.encode("utf-8", "surrogateescape")

    if float_formatter is not None:
        parts = text.split()
        if 1 <= len(parts) <= 4:
            try:
                values = tuple(float(part) for part in parts)
                if float_formatter(values) == text:
                    return TYPE_FLOAT, encode_scalar(TYPE_FLOAT, values)
            except (TypeError, ValueError, OverflowError):
                pass

    try:
        encoded = text.encode("ascii")
        blob = base64.b64decode(encoded, validate=True)
        if base64.b64encode(blob).decode("ascii") == text:
            return TYPE_BLOB, blob
    except (ValueError, UnicodeEncodeError):
        pass

    return TYPE_STRING, text.encode("utf-8", "surrogateescape")


class PackedSectionCodec:
    def __init__(self, *, max_depth=DEFAULT_MAX_DEPTH,
                 max_nodes=DEFAULT_MAX_NODES,
                 max_string_table_bytes=DEFAULT_MAX_STRING_TABLE_BYTES):
        self.max_depth = int(max_depth)
        self.max_nodes = int(max_nodes)
        self.max_string_table_bytes = int(max_string_table_bytes)
        if self.max_depth < 0 or self.max_nodes < 1 or self.max_string_table_bytes < 1:
            raise ValueError("Codec limits must be positive (max_depth may be zero)")

    @staticmethod
    def detect(data):
        try:
            view = memoryview(data)
            return len(view) >= 4 and bytes(view[:4]) == MAGIC_BYTES
        except TypeError:
            return False

    @staticmethod
    def inspect(data):
        raw = bytes(data)
        if len(raw) < 5:
            return {"is_packed_section": False, "reason": "short_header",
                    "size": len(raw)}
        magic = struct.unpack_from("<I", raw)[0]
        return {
            "is_packed_section": magic == MAGIC, "magic": magic,
            "magic_hex": "0x%08X" % magic, "version": raw[4],
            "size": len(raw), "supported_version": raw[4] == VERSION_0,
        }

    def decode_file(self, path, *, use_mmap=True, **options):
        """Decode a file directly; mmap mode avoids copying the whole resource."""
        if not use_mmap:
            with open(path, "rb") as stream:
                return self.decode(stream.read(), **options)
        with open(path, "rb") as stream:
            if os.fstat(stream.fileno()).st_size == 0:
                return self.decode(b"", **options)
            mapped = mmap.mmap(
                stream.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            document = self.decode(mapped, **options)
        except Exception:
            try:
                mapped.close()
            except BufferError:
                pass
            raise
        document.source_owner = mapped
        return document

    def decode(self, data, *, layout="auto", allow_unknown_version=False,
               profile=None):
        if isinstance(data, bytes):
            raw = data
        else:
            try:
                source_view = memoryview(data)
            except TypeError as exc:
                raise TypeError("data must be bytes-like") from exc
            if not source_view.c_contiguous:
                raise PackedSectionFormatError(
                    "Input memoryview must be contiguous")
            try:
                source_view = source_view.cast("B")
            except TypeError:
                raise PackedSectionFormatError(
                    "Input must expose byte-sized data")
            raw = source_view if source_view.readonly else bytes(source_view)
        if len(raw) < 5 or bytes(raw[:4]) != MAGIC_BYTES:
            raise PackedSectionFormatError("Input does not contain PackedSection magic")
        version = raw[4]
        if version != VERSION_0 and not allow_unknown_version:
            raise PackedSectionVersionError("Unsupported version %d" % version)
        if layout not in ("auto", "HI", "IH"):
            raise ValueError("layout must be auto, HI, or IH")
        selected_profile = get_profile(profile)
        if selected_profile is not None:
            if layout == "auto":
                layouts = (selected_profile.record_layout,)
            else:
                layouts = (layout,)
        else:
            layouts = ("HI", "IH") if layout == "auto" else (layout,)
        names, position = self._read_string_table(raw)
        view = raw if isinstance(raw, memoryview) else memoryview(raw)
        errors, candidates = [], []
        for selected in layouts:
            counter = [0]
            try:
                root, consumed = self._parse_node(
                    view, position, len(view), names, selected, 0, counter,
                    selected_profile)
                doc = PackedSectionDocument(
                    version=version, string_table=names, root=root,
                    record_layout=selected, trailing_data=view[consumed:],
                    original_bytes=raw, source_size=len(raw),
                    profile_name=(selected_profile.name
                                  if selected_profile is not None else None),
                    metadata={"node_count": counter[0],
                              "source_sha256": hashlib.sha256(raw).hexdigest()})
                doc.metadata["original_tree"] = self._fingerprint(doc)
                candidates.append(doc)
            except (PackedSectionError, struct.error, IndexError) as exc:
                errors.append("%s: %s" % (selected, exc))
        if len(candidates) == 2:
            first, second = candidates
            first_tree = (first.string_table, self._node_signature(first.root),
                          first.trailing_data)
            second_tree = (second.string_table, self._node_signature(second.root),
                           second.trailing_data)
            if first_tree != second_tree:
                raise PackedSectionFormatError(
                    "PackedSection record layout is ambiguous; specify layout='HI' or 'IH'")
        if candidates:
            return candidates[0]
        raise PackedSectionFormatError(
            "Unable to parse PackedSection: " + "; ".join(errors))

    @staticmethod
    def _find_string_terminator(data, start):
        if isinstance(data, bytes):
            return data.find(b"\x00", start)
        for index in range(start, len(data)):
            if data[index] == 0:
                return index
        return -1

    def _read_string_table(self, data):
        pos, names, total = 5, [], 0
        while True:
            if pos >= len(data):
                raise PackedSectionFormatError("String table terminator is missing")
            end = self._find_string_terminator(data, pos)
            if end < 0:
                raise PackedSectionFormatError("String table is truncated")
            if end == pos:
                return names, pos + 1
            total += end - pos + 1
            if total > self.max_string_table_bytes:
                raise PackedSectionFormatError("String table exceeds configured limit")
            names.append(_decode_table_name(bytes(data[pos:end])))
            if len(names) > MAX_STRING_TABLE_ENTRIES:
                raise PackedSectionFormatError("String table exceeds 16-bit table capacity")
            pos = end + 1

    @staticmethod
    def _payload_slice(data, start, end):
        length = end - start
        if length >= ZERO_COPY_MIN_BYTES:
            return data[start:end]
        return bytes(data[start:end])

    def _parse_node(self, data, offset, limit, names, layout, depth, counter,
                    profile=None):
        if depth > self.max_depth:
            raise PackedSectionFormatError("Nesting depth exceeds configured limit")
        counter[0] += 1
        if counter[0] > self.max_nodes:
            raise PackedSectionFormatError("Node count exceeds configured limit")
        if offset < 0 or limit > len(data) or offset + 6 > limit:
            raise PackedSectionFormatError("Invalid node boundary")
        child_count, own_descriptor = _header_struct(profile).unpack_from(
            data, offset)
        max_children, max_key_index = _profile_limits(profile)
        if child_count < 0 or child_count > max_children:
            raise PackedSectionFormatError("Child count is outside profile limits")
        own_type = (own_descriptor >> 28) & 15
        own_length = own_descriptor & DESCRIPTOR_LENGTH_MASK
        records = offset + 6
        payload = records + child_count * 6
        if payload > limit or own_length > limit - payload:
            raise PackedSectionFormatError("Own payload exceeds node boundary")
        own_raw = self._payload_slice(data, payload, payload + own_length)
        cursor = payload + own_length
        previous_end = own_length
        node = PackedNode(node_kind="section", data_type=own_type,
                          raw_data=own_raw, source_offset=offset)
        for index in range(child_count):
            record = records + index * 6
            record_struct = _record_struct(layout, profile)
            if layout == "HI":
                name_index, descriptor = record_struct.unpack_from(data, record)
            else:
                descriptor, name_index = record_struct.unpack_from(data, record)
            if name_index < 0 or name_index > max_key_index:
                raise PackedSectionFormatError(
                    "Child string-table index is outside profile limits")
            if name_index >= len(names):
                raise PackedSectionFormatError("Child string-table index out of range")
            child_type = (descriptor >> 28) & 15
            relative_end = descriptor & DESCRIPTOR_LENGTH_MASK
            if relative_end < previous_end:
                raise PackedSectionFormatError("Child offsets are not monotonic")
            child_end = payload + relative_end
            if child_end < cursor or child_end > limit:
                raise PackedSectionFormatError("Child payload exceeds parent boundary")
            if child_type == TYPE_DATA_SECTION:
                child, consumed = self._parse_node(
                    data, cursor, child_end, names, layout, depth + 1, counter,
                    profile)
                if consumed != child_end:
                    raise PackedSectionFormatError("Nested section size mismatch")
            else:
                child = PackedNode(
                    node_kind="value", data_type=child_type,
                    raw_data=self._payload_slice(data, cursor, child_end),
                    source_offset=cursor, source_end=child_end)
            child.name = names[name_index]
            child.name_index = name_index
            child.source_end = child_end
            node.children.append(child)
            cursor, previous_end = child_end, relative_end
        node.source_end = cursor
        return node, cursor

    @staticmethod
    def _node_signature(node):
        return (node.name, node.name_index, node.node_kind, node.data_type,
                node.raw_data, tuple(PackedSectionCodec._node_signature(c)
                                     for c in node.children))

    def _fingerprint(self, doc):
        return (tuple(doc.string_table), self._node_signature(doc.root),
                doc.record_layout, doc.version, doc.trailing_data,
                doc.profile_name)

    def validate(self, document):
        if not isinstance(document, PackedSectionDocument):
            raise TypeError("document must be PackedSectionDocument")
        errors, counter = [], [0]
        if not isinstance(document.root, PackedNode):
            raise TypeError("document.root must be PackedNode")
        if document.root.node_kind != "section":
            errors.append("PackedSection root must be a section")
        if (not isinstance(document.version, int) or isinstance(document.version, bool)
                or not 0 <= document.version <= 255):
            errors.append("Version must be an unsigned byte")
        if document.version != VERSION_0:
            errors.append("Unsupported version %r" % document.version)
        if document.record_layout not in ("HI", "IH"):
            errors.append("Unsupported record layout")
        try:
            profile = get_profile(document.profile_name)
        except ValueError as exc:
            errors.append(str(exc))
            profile = None
        max_children, max_key_index = _profile_limits(profile)
        if not isinstance(document.trailing_data, (bytes, bytearray, memoryview)):
            errors.append("trailing_data must be a bytes-like object")
        elif (isinstance(document.trailing_data, memoryview)
                and not document.trailing_data.c_contiguous):
            errors.append("trailing_data memoryview must be contiguous")
        if len(document.string_table) > MAX_STRING_TABLE_ENTRIES:
            errors.append("String table exceeds 16-bit table capacity")
        for name in document.string_table:
            if not isinstance(name, str) or "\x00" in name:
                errors.append("Invalid string-table entry")

        def visit(node, depth):
            counter[0] += 1
            if depth > self.max_depth:
                errors.append("Nesting depth exceeds configured limit")
                return
            if counter[0] > self.max_nodes:
                errors.append("Node count exceeds configured limit")
                return
            if node.node_kind not in ("section", "value"):
                errors.append("Invalid node kind")
            if (not isinstance(node.data_type, int) or isinstance(node.data_type, bool)
                    or not 0 <= node.data_type <= 15):
                errors.append("Invalid data type")
            if not isinstance(node.raw_data, (bytes, bytearray, memoryview)):
                errors.append("raw_data must be a bytes-like object")
            elif isinstance(node.raw_data, memoryview) and not node.raw_data.c_contiguous:
                errors.append("raw_data memoryview must be contiguous")
            if node.node_kind == "value" and node.children:
                errors.append("Scalar nodes cannot have children")
            if (node.node_kind == "section"
                    and len(node.children) > max_children):
                errors.append("Child count exceeds profile limit")
            for child in node.children:
                if not isinstance(child.name, str) or "\x00" in child.name:
                    errors.append("Child name is invalid")
                invalid_index = (
                    not isinstance(child.name_index, int)
                    or isinstance(child.name_index, bool)
                    or not 0 <= child.name_index <= max_key_index
                    or child.name_index >= len(document.string_table)
                )
                if child.name_index is not None and invalid_index:
                    errors.append("Child string-table index is invalid")
                if child.node_kind == "value" and child.data_type == TYPE_DATA_SECTION:
                    errors.append("Scalar children cannot use DATA_SECTION type")
                visit(child, depth + 1)
        visit(document.root, 0)
        return errors

    def analyze(self, document):
        """Return structural statistics without decoding or changing scalar data."""
        if not isinstance(document, PackedSectionDocument):
            raise TypeError("document must be PackedSectionDocument")
        stats = {
            "node_count": 0, "section_count": 0, "value_count": 0,
            "max_depth": 0, "max_children": 0, "raw_payload_bytes": 0,
            "trailing_bytes": len(document.trailing_data),
            "duplicate_sibling_names": 0, "type_counts": {},
            "unknown_type_counts": {},
        }

        def visit(node, depth):
            stats["node_count"] += 1
            stats["max_depth"] = max(stats["max_depth"], depth)
            stats["raw_payload_bytes"] += len(node.raw_data)
            stats["type_counts"][str(node.data_type)] = (
                stats["type_counts"].get(str(node.data_type), 0) + 1)
            if node.data_type > TYPE_ERROR:
                stats["unknown_type_counts"][str(node.data_type)] = (
                    stats["unknown_type_counts"].get(str(node.data_type), 0) + 1)
            if node.node_kind == "section":
                stats["section_count"] += 1
                stats["max_children"] = max(stats["max_children"], len(node.children))
                names = [child.name for child in node.children]
                stats["duplicate_sibling_names"] += len(names) - len(set(names))
                for child in node.children:
                    visit(child, depth + 1)
            else:
                stats["value_count"] += 1

        visit(document.root, 0)
        stats["string_table_entries"] = len(document.string_table)
        stats["string_table_bytes"] = sum(
            len(_encode_table_name(name)) + 1 for name in document.string_table)
        stats["record_layout"] = document.record_layout
        stats["profile"] = document.profile_name
        stats["version"] = document.version
        return stats

    @staticmethod
    def _collect_names(root):
        result = []

        def walk(node):
            for child in node.children:
                result.append(child.name)
                walk(child)
        walk(root)
        return result

    def _prepare_encoding(self, document, mode, target_layout):
        if not isinstance(document, PackedSectionDocument):
            raise TypeError("document must be PackedSectionDocument")
        if mode not in ("preserve", "canonical"):
            raise ValueError("mode must be preserve or canonical")
        if target_layout not in (None, "HI", "IH"):
            raise ValueError("target_layout must be HI or IH")
        errors = self.validate(document)
        if errors:
            raise PackedSectionFormatError("; ".join(errors))
        profile = get_profile(document.profile_name)
        layout = target_layout or (
            (profile.record_layout if profile is not None else "HI")
            if mode == "canonical" else document.record_layout)
        if mode == "canonical":
            names = sorted(set(
                document.string_table + self._collect_names(document.root)))
        else:
            names = list(document.string_table)
            known = set(names)
            for name in self._collect_names(document.root):
                if name not in known:
                    names.append(name)
                    known.add(name)
        if len(names) > MAX_STRING_TABLE_ENTRIES:
            raise PackedSectionFormatError(
                "String table exceeds 16-bit table capacity")
        table_size = 1
        indexes = {}
        for index, name in enumerate(names):
            if not isinstance(name, str) or "\x00" in name:
                raise PackedSectionFormatError("Invalid string-table entry")
            encoded = _encode_table_name(name)
            table_size += len(encoded) + 1
            indexes.setdefault(name, index)
        if table_size > self.max_string_table_bytes:
            raise PackedSectionFormatError(
                "String table exceeds configured limit")
        max_children, max_key_index = _profile_limits(profile)
        for name in self._collect_names(document.root):
            if indexes[name] > max_key_index:
                raise PackedSectionFormatError(
                    "Child string-table index exceeds profile limit")
        # Complete a size/bounds pass before the first writer call so malformed
        # documents never leave a partially emitted PackedSection stream.
        self._node_encoded_size(document.root, max_children=max_children)
        return layout, names, indexes, profile

    @staticmethod
    def _write_all(writer, data):
        view = memoryview(data)
        written = 0
        while written < len(view):
            count = writer.write(view[written:])
            if count is None:
                raise OSError("Binary writer returned no byte count")
            if not isinstance(count, int) or count <= 0:
                raise OSError("Binary writer made no forward progress")
            if count > len(view) - written:
                raise OSError("Binary writer reported an invalid byte count")
            written += count
        return written

    def _node_encoded_size(self, node, depth=0, max_children=MAX_CHILDREN):
        if depth > self.max_depth or node.node_kind != "section":
            raise PackedSectionFormatError("Invalid nested section")
        if len(node.children) > max_children:
            raise PackedSectionFormatError("Child count exceeds profile limit")
        own_length = len(node.raw_data)
        if own_length > DESCRIPTOR_LENGTH_MASK:
            raise PackedSectionFormatError(
                "Own data exceeds 28-bit descriptor")
        total = 6 + len(node.children) * 6 + own_length
        payload_end = own_length
        for child in node.children:
            if child.node_kind == "section":
                child_size = self._node_encoded_size(
                    child, depth + 1, max_children)
            elif child.node_kind == "value" and child.data_type != TYPE_DATA_SECTION:
                child_size = len(child.raw_data)
            else:
                raise PackedSectionFormatError("Invalid scalar child")
            payload_end += child_size
            if payload_end > DESCRIPTOR_LENGTH_MASK:
                raise PackedSectionFormatError(
                    "Child data exceeds 28-bit descriptor")
            total += child_size
        if not 0 <= node.data_type <= 15:
            raise PackedSectionFormatError("Invalid own type")
        return total

    def _write_node_to(self, writer, node, indexes, layout, depth=0,
                       preserve_indices=False, string_table=None,
                       profile=None):
        if depth > self.max_depth:
            raise PackedSectionFormatError("Nesting depth exceeds configured limit")
        own_length = len(node.raw_data)
        if own_length > DESCRIPTOR_LENGTH_MASK:
            raise PackedSectionFormatError(
                "Own data exceeds 28-bit descriptor")
        max_children, max_key_index = _profile_limits(profile)
        if len(node.children) > max_children:
            raise PackedSectionFormatError("Child count exceeds profile limit")
        child_sizes = []
        payload_end = own_length
        for child in node.children:
            if child.node_kind == "section":
                child_size = self._node_encoded_size(
                    child, depth + 1, max_children)
            elif child.node_kind == "value" and child.data_type != TYPE_DATA_SECTION:
                child_size = len(child.raw_data)
            else:
                raise PackedSectionFormatError("Invalid scalar child")
            payload_end += child_size
            if payload_end > DESCRIPTOR_LENGTH_MASK:
                raise PackedSectionFormatError(
                    "Child data exceeds 28-bit descriptor")
            child_sizes.append(child_size)

        own_descriptor = (node.data_type << 28) | own_length
        written = self._write_all(
            writer, _header_struct(profile).pack(
                len(node.children), own_descriptor))
        relative_end = own_length
        for child, child_size in zip(node.children, child_sizes):
            child_type = (
                TYPE_DATA_SECTION if child.node_kind == "section"
                else child.data_type)
            relative_end += child_size
            descriptor = (child_type << 28) | relative_end
            idx = indexes.get(child.name)
            if (preserve_indices and string_table is not None
                    and child.name_index is not None
                    and 0 <= child.name_index <= max_key_index
                    and child.name_index < len(string_table)
                    and string_table[child.name_index] == child.name):
                idx = child.name_index
            if idx is None or not 0 <= idx <= max_key_index:
                raise PackedSectionFormatError(
                    "Child string-table index exceeds profile limit")
            record_struct = _record_struct(layout, profile)
            record = (
                record_struct.pack(idx, descriptor) if layout == "HI"
                else record_struct.pack(descriptor, idx))
            written += self._write_all(writer, record)

        written += self._write_all(writer, node.raw_data)
        for child in node.children:
            if child.node_kind == "section":
                written += self._write_node_to(
                    writer, child, indexes, layout, depth + 1,
                    preserve_indices, string_table, profile)
            else:
                written += self._write_all(writer, child.raw_data)
        return written

    def encode_to(self, document, writer, *, mode="preserve",
                  target_layout=None):
        """Encode to a binary writer without assembling intermediate payloads.

        The writer must provide write(bytes-like) and may perform short writes.
        This method does not close, flush, seek, or truncate the writer.
        """
        if not callable(getattr(writer, "write", None)):
            raise TypeError("writer must provide write(bytes-like)")
        if not isinstance(document, PackedSectionDocument):
            raise TypeError("document must be PackedSectionDocument")
        unchanged = (
            mode == "preserve" and
            target_layout in (None, document.record_layout) and
            document.original_bytes is not None and
            document.metadata.get("original_tree") == self._fingerprint(document)
        )
        if unchanged:
            return self._write_all(writer, document.original_bytes)

        layout, names, indexes, profile = self._prepare_encoding(
            document, mode, target_layout)
        written = 0
        written += self._write_all(writer, MAGIC_BYTES)
        written += self._write_all(writer, bytes((document.version,)))
        for name in names:
            written += self._write_all(writer, _encode_table_name(name))
            written += self._write_all(writer, bytes((0,)))
        written += self._write_all(writer, bytes((0,)))
        written += self._write_node_to(
            writer, document.root, indexes, layout, depth=0,
            preserve_indices=(mode == "preserve"), string_table=names,
            profile=profile)
        if document.trailing_data:
            written += self._write_all(writer, document.trailing_data)
        return written

    def encode(self, document, *, mode="preserve", target_layout=None):
        """Return encoded bytes; use encode_to() to avoid the final in-memory copy."""
        import io
        output = io.BytesIO()
        self.encode_to(
            document, output, mode=mode, target_layout=target_layout)
        return output.getvalue()


def decode(data, **options):
    return PackedSectionCodec().decode(data, **options)


def decode_file(path, **options):
    return PackedSectionCodec().decode_file(path, **options)


def encode(document, **options):
    return PackedSectionCodec().encode(document, **options)


def encode_to(document, writer, **options):
    return PackedSectionCodec().encode_to(document, writer, **options)


def is_packed_section(data):
    return PackedSectionCodec.detect(data)


__all__ = [
    "MAGIC", "MAGIC_BYTES", "VERSION_0",
    "MAX_CHILDREN", "MAX_KEY_INDEX", "MAX_CHILDREN_U16",
    "MAX_KEY_INDEX_U16", "MAX_STRING_TABLE_ENTRIES", "ZERO_COPY_MIN_BYTES",
    "PackedSectionProfile", "BIGWORLD_2_0_1_PROFILE",
    "BIGWORLD_2_0_1_SHIPPED_PROFILE", "WOT_CLIENT_PROFILE",
    "WOT_14_4_1_PROFILE", "WOT_U16_COMPAT_PROFILE",
    "LEGACY_IH_COMPAT_PROFILE", "PACKED_SECTION_PROFILES", "get_profile",
    "decode_integer_cast", "decode_matrix34", "encode_matrix34",
    "decrypt_encrypted_blob", "encrypt_encrypted_blob",
    "scalar_to_text", "scalar_from_text", "infer_scalar_from_text",
    "TYPE_DATA_SECTION", "TYPE_STRING", "TYPE_INT", "TYPE_FLOAT",
    "TYPE_BOOL", "TYPE_BLOB", "TYPE_ENCRYPTED_BLOB", "TYPE_ERROR",
    "PackedSectionError", "PackedSectionFormatError", "PackedSectionVersionError",
    "PackedNode", "PackedSectionDocument", "PackedSectionCodec",
    "decode", "decode_file", "encode", "encode_to", "is_packed_section",
    "decode_scalar", "encode_scalar",
    "scalar_document_value", "decode_packed_section",
    "to_legacy_typed_document", "encode_legacy_typed_document",
]


# Lossless typed-document adapters shared by extension-specific workers.
def scalar_document_value(type_id, raw):
    raw = bytes(raw)
    kind = "unknown"
    value = None
    if type_id == 1:
        kind = "string"
    elif type_id == 2 and len(raw) in (0, 1, 2, 4, 8):
        kind = "int"
    elif type_id == 3 and len(raw) in (0, 4, 8, 12, 16, 48):
        kind = "float"
    elif type_id == 4:
        kind = "bool"
    elif type_id in (5, 6):
        kind = "blob" if type_id == 5 else "encrypted_blob"
    if kind != "unknown":
        value = scalar_to_text(type_id, raw)
    else:
        value = base64.b64encode(raw).decode("ascii")
    result = {
        "type": kind, "type_id": int(type_id), "value": value,
        "value_display": value, "original_value": value,
        "raw_base64": base64.b64encode(raw).decode("ascii"),
    }
    if type_id == 3 and len(raw) == 48:
        values = struct.unpack("<12f", raw)
        rows = [
            list(values[index * 3:index * 3 + 3])
            for index in range(4)
        ]
        result["matrix34_rows"] = rows
        result["original_matrix34_rows"] = [
            list(row) for row in rows
        ]
    return result


def decode_packed_section(data, codec=None):
    """Decode WoT wire data first, then the explicit legacy IH variant."""
    codec = codec or PackedSectionCodec()
    try:
        return codec.decode(data, profile=WOT_CLIENT_PROFILE)
    except ValueError as wot_error:
        try:
            return codec.decode(data, profile=WOT_U16_COMPAT_PROFILE)
        except ValueError:
            try:
                return codec.decode(data, profile=LEGACY_IH_COMPAT_PROFILE)
            except ValueError:
                raise wot_error


def to_legacy_typed_document(data, extension, codec=None):
    packed = decode_packed_section(data, codec)
    names = packed.string_table

    def convert(node, name="root", name_index=None):
        raw = node.raw_data
        if node.node_kind == "value":
            result = {"name": name, "name_index": name_index, "node_kind": "value"}
            result.update(scalar_document_value(node.data_type, raw))
            return result
        result = {
            "name": name, "name_index": name_index,
            "node_kind": "section", "type": "section",
            "type_id": 0, "children": [],
        }
        if node.data_type != 0 or raw:
            result["self_value"] = scalar_document_value(node.data_type, raw)
        for child in node.children:
            result["children"].append(convert(
                child, names[child.name_index], child.name_index))
        return result

    return {
        "format": "BigWorldPackedSection",
        "format_version": packed.version,
        "magic": "0x62A14E45",
        "record_layout": packed.record_layout,
        "resource_extension": extension,
        "source_size": len(data),
        "root": convert(packed.root),
        "packed_section_metadata": packed.to_dict(),
    }


def _typed_scalar_bytes(item):
    kind = item.get("type", "unknown")
    type_id = int(item.get("type_id", -1))
    value = str(item.get("value", ""))
    matrix_rows = item.get("matrix34_rows")
    original_matrix_rows = item.get("original_matrix34_rows")
    matrix_edited = (
        matrix_rows is not None and matrix_rows != original_matrix_rows)
    if (item.get("original_value") is not None
            and value == item.get("original_value")
            and not matrix_edited):
        try:
            return type_id, base64.b64decode(
                item.get("raw_base64", "").encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid original scalar bytes: %s" % exc)
    if matrix_edited:
        if type_id != 3 or not isinstance(matrix_rows, (list, tuple)):
            raise ValueError("Matrix34 rows are valid only for FLOAT type 3")
        if len(matrix_rows) != 4 or any(
                not isinstance(row, (list, tuple)) or len(row) != 3
                for row in matrix_rows):
            raise ValueError("Matrix34 must contain exactly four rows of three floats")
        try:
            values = [float(value) for row in matrix_rows for value in row]
            return 3, struct.pack("<12f", *values)
        except (TypeError, ValueError, OverflowError, struct.error) as exc:
            raise ValueError("Invalid Matrix34 values: %s" % exc)
    if kind == "string" or type_id == 1:
        output, index = [], 0
        escapes = {"r": "\r", "n": "\n", "t": "\t", "\\": "\\"}
        while index < len(value):
            if value[index] == "\\" and index + 1 < len(value) and value[index + 1] in escapes:
                output.append(escapes[value[index + 1]])
                index += 2
            else:
                output.append(value[index])
                index += 1
        return 1, "".join(output).encode("utf-8")
    if kind == "int" or type_id == 2:
        number = int(value)
        if number == 0:
            return 2, b""
        for fmt, low, high in (
            ("<b", -128, 127), ("<h", -32768, 32767),
            ("<i", -2147483648, 2147483647),
            ("<q", -(1 << 63), (1 << 63) - 1),
        ):
            if low <= number <= high:
                return 2, struct.pack(fmt, number)
        raise ValueError("Integer is outside signed 64-bit range")
    if kind == "float" or type_id == 3:
        values = [float(part) for part in value.split()]
        if len(values) not in (1, 2, 3, 4, 12):
            raise ValueError("Float payload must contain 1, 2, 3, 4, or 12 values")
        return 3, struct.pack("<" + "f" * len(values), *values)
    if kind == "bool" or type_id == 4:
        normalized = value.lower()
        if normalized not in ("true", "false", "1", "0"):
            raise ValueError("Boolean must be true or false")
        # BigWorld asBool uses ownDataLen > 0; false is therefore empty.
        return 4, b"\x01" if normalized in ("true", "1") else b""
    if kind == "blob" or type_id == 5:
        try:
            return 5, base64.b64decode(value.encode("ascii"), validate=True)
        except (ValueError, UnicodeEncodeError) as exc:
            raise ValueError("Invalid blob base64: %s" % exc)
    if kind == "encrypted_blob" or type_id == 6:
        raise ValueError("Encrypted blobs cannot be edited without an explicit key")
    raise ValueError("Unknown scalar values must remain byte-for-byte unchanged")


def encode_legacy_typed_document(document, codec=None):
    """Convert the editable legacy view back to the generic codec tree."""
    metadata = document.get("packed_section_metadata")
    if metadata is None:
        raise ValueError("This sidecar has no raw PackedSection metadata")
    version = metadata.get("version", 0)
    layout = metadata.get("record_layout", "HI")
    names = list(metadata.get("string_table", []))
    try:
        trailing = base64.b64decode(
            metadata.get("trailing_b64", "").encode("ascii"), validate=True)
    except (ValueError, UnicodeEncodeError) as exc:
        raise ValueError("Invalid trailing bytes metadata: %s" % exc)

    def resolve_name_index(item, root=False):
        name = item.get("name")
        name_index = item.get("name_index")
        if root:
            return None
        if not isinstance(name, str) or not name or "\x00" in name:
            raise ValueError("Every non-root typed node needs a valid name")
        if (not isinstance(name_index, int) or isinstance(name_index, bool)
                or name_index < 0 or name_index > 65535):
            name_index = None
        if name_index is None or name_index >= len(names) or names[name_index] != name:
            try:
                name_index = names.index(name)
            except ValueError:
                name_index = len(names)
                if name_index > 65535:
                    raise ValueError("PackedSection string table exceeds uint16 indices")
                names.append(name)
            item["name_index"] = name_index
        return name_index

    def build(item, root=False):
        kind = item.get("node_kind", "section")
        name = item.get("name")
        name_index = resolve_name_index(item, root=root)
        if kind == "value":
            data_type, raw = _typed_scalar_bytes(item)
            if data_type == 0:
                raise ValueError("A scalar child cannot have DATA_SECTION type")
            return PackedNode(name=name, name_index=name_index,
                              node_kind="value", data_type=data_type,
                              raw_data=raw)
        if kind != "section":
            raise ValueError("Invalid typed node kind")
        own = item.get("self_value")
        if own is None:
            own_type, own_raw = 0, b""
        else:
            own_type, own_raw = _typed_scalar_bytes(own)
        children = [build(child) for child in item.get("children", [])]
        return PackedNode(name=name, name_index=name_index,
                          node_kind="section", data_type=own_type,
                          raw_data=own_raw, children=children)

    root = build(document.get("root", {}), True)
    packed = PackedSectionDocument(
        version=version, string_table=names, root=root,
        record_layout=layout, trailing_data=trailing,
        profile_name=metadata.get("profile"))
    return (codec or PackedSectionCodec()).encode(packed, mode="preserve")
