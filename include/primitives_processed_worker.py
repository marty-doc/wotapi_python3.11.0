"""Lossless reader/writer for World of Tanks .primitives_processed resources.

The file is a BinSection container, not a PackedSection.  The original section
payloads and directory metadata are retained; known vertex/index streams also
have an editable semantic view.  Unknown streams are never guessed or dropped.
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import os
import struct
import tempfile
import traceback
from pathlib import Path

MAGIC = b"\x65\x4e\xa1\x42"
MAX_SECTIONS = 100_000
MAX_ITEMS = 10_000_000
VERTEX_FORMATS = {
    "xyznuv": (32, True, 1, False, False),
    "BPVTxyznuv": (24, False, 1, False, False),
    "BPVTxyznuvtb": (32, False, 1, False, True),
    "BPVTxyznuviiiww": (32, False, 1, True, False),
    "BPVTxyznuviiiwwtb": (40, False, 1, True, True),
    "xyznuvtb": (40, True, 1, False, True),
    "xyznuviiiwwtb": (48, True, 1, True, True),
    "xyznuvuv": (32, False, 2, False, False),
    "BPVTxyznuvuv": (32, False, 2, False, False),
    "xyznuvuvtb": (40, False, 2, False, True),
    "BPVTxyznuvuvtb": (40, False, 2, False, True),
    "xyznuvuviiiww": (40, False, 2, True, False),
    "BPVTxyznuvuviiiww": (40, False, 2, True, False),
    "xyznuvuviiiwwtb": (48, False, 2, True, True),
    "BPVTxyznuvuviiiwwtb": (48, False, 2, True, True),
}


def _b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def _unb64(value: str) -> bytes:
    try:
        return base64.b64decode(value.encode("ascii"), validate=True)
    except (AttributeError, UnicodeEncodeError, ValueError) as exc:
        raise ValueError("Invalid base64 field: %s" % exc) from exc


def _align4(value: int) -> int:
    return (value + 3) & ~3


def _cstr(data: bytes, offset: int, size: int) -> str:
    if offset < 0 or size < 0 or offset + size > len(data):
        raise ValueError("Fixed string outside section")
    raw = data[offset:offset + size].split(b"\x00", 1)[0]
    try:
        return raw.decode("ascii")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def _unpack_normal_101010(packed: int) -> list[float]:
    # The legacy stream uses signed 11:11:10 components, not three equal
    # 10-bit fields.  Bit 21 is unused.
    x = packed & 0x7ff
    y = (packed >> 11) & 0x7ff
    z = (packed >> 22) & 0x3ff
    if x & 0x400:
        x -= 0x800
    if y & 0x400:
        y -= 0x800
    if z & 0x200:
        z -= 0x400
    values = [x / 1023.0, y / 1023.0, z / 511.0]
    length = math.sqrt(sum(v * v for v in values))
    return [v / length for v in values] if length > 1e-8 else [0.0, 0.0, 1.0]


def _unpack_normal_bpvt(packed: int) -> list[float]:
    values = [((packed >> shift) & 0xff) / 127.5 - 1.0
              for shift in (0, 8, 16)]
    length = math.sqrt(sum(v * v for v in values))
    return [v / length for v in values] if length > 1e-8 else [0.0, 0.0, 1.0]


def _pack_normal_101010(values) -> int:
    packed = 0
    for shift, component, bits, scale in (
            (0, values[0], 11, 1023.0),
            (11, values[1], 11, 1023.0),
            (22, values[2], 10, 511.0)):
        signed = int(round(max(-1.0, min(1.0, float(component))) * scale))
        signed = max(-(1 << (bits - 1)), min((1 << (bits - 1)) - 1, signed))
        packed |= (signed & ((1 << bits) - 1)) << shift
    return packed & 0xffffffff


def _pack_normal_bpvt(values) -> int:
    packed = 0
    for shift, component in zip((0, 8, 16), values):
        signed = int(round(-max(-1.0, min(1.0, float(component))) * 127.0))
        signed = max(-128, min(127, signed))
        packed |= ((signed & 0xff) ^ 0x7f) << shift
    return packed & 0xffffffff


def _unpack_normal_1010102(packed: int) -> list[float]:
    values = []
    for shift in (0, 10, 20):
        value = (packed >> shift) & 0x3ff
        if value & 0x200:
            value -= 0x400
        values.append(value / 511.0)
    length = math.sqrt(sum(v * v for v in values))
    return [v / length for v in values] if length > 1e-8 else [0.0, 0.0, 1.0]


def _pack_normal_1010102(values) -> int:
    packed = 0
    for shift, component in zip((0, 10, 20), values):
        signed = int(round(max(-1.0, min(1.0, float(component))) * 511.0))
        signed = max(-511, min(511, signed))
        packed |= (signed & 0x3ff) << shift
    return packed & 0xffffffff


def _sequence_close(left, right, tolerance=1e-7) -> bool:
    return (isinstance(left, (list, tuple)) and len(left) == len(right) and
            all(abs(float(a) - float(b)) <= tolerance
                for a, b in zip(left, right)))


def _normal_close(left, right, tolerance=1e-6) -> bool:
    return (isinstance(left, (list, tuple)) and len(left) == 3 and
            all(abs(float(a) - float(b)) <= tolerance
                for a, b in zip(left, right)))


def _vertex_layout(format_name: str):
    """Return verified vertex layout facts or None for an unknown format."""
    if format_name in ("set3/xyznuv", "set3/xyznuvtb"):
        return {
            "stride": 16 if format_name.endswith("xyznuv") else 24,
            "real_normals": False, "uv_sets": 1, "bones": False,
            "tangents": format_name.endswith("tb"),
            "bpvt": False, "quantized": "set3_snorm16",
            "normal_encoding": "snorm_10_10_10_2",
            "position_encoding": "visual_bbox_snorm16",
            "uv_encoding": "snorm16_x16",
        }
    if format_name in ("set3/xyznuvpc", "set3/xyznuvtbpc"):
        return {
            "stride": 24 if format_name.endswith("uvpc") else 32,
            "real_normals": False, "uv_sets": 1, "bones": False,
            "tangents": format_name.endswith("tbpc"),
            "bpvt": True, "classic_bpvt": True,
            "uv_encoding": "float16", "trailing_padding": 4,
        }

    name = format_name
    if name in VERTEX_FORMATS:
        stride, real_normals, uv_sets, bones, tangents = VERTEX_FORMATS[name]
        return {
            "stride": stride, "real_normals": real_normals,
            "uv_sets": uv_sets, "bones": bones, "tangents": tangents,
            "bpvt": name.startswith("BPVT"),
        }

    # Conservative dynamic layout for recognizable token combinations.
    name = format_name.replace("set3/", "")
    bpvt = name.startswith("BPVT")
    body = name[4:] if bpvt else name
    if not body.startswith("xyznuv"):
        return None
    real_normals = body == "xyznuv" or body in (
        "xyznuvtb", "xyznuviiiwwtb")
    uv_sets = body.count("uv")
    if uv_sets not in (1, 2):
        return None
    bones = "iii" in body and "ww" in body
    tangents = "tb" in body
    stride = 12 + (12 if real_normals else 4) + uv_sets * 8
    stride += 8 if bones else 0
    stride += 8 if tangents else 0
    return {
        "stride": stride, "real_normals": real_normals,
        "uv_sets": uv_sets, "bones": bones, "tangents": tangents,
        "bpvt": bpvt,
    }


def parse_directory(data: bytes) -> tuple[list[dict], int, int]:
    """Parse the end-of-file section directory and retain all opaque metadata."""
    data = bytes(data)
    if len(data) < 8 or data[:4] != MAGIC:
        raise ValueError("Invalid .primitives_processed magic")
    table_length = struct.unpack_from("<I", data, len(data) - 4)[0]
    table_start = len(data) - 4 - table_length
    if table_length <= 0 or table_start < 4:
        raise ValueError("Invalid section table length")

    entries = []
    cursor = table_start
    table_end = len(data) - 4
    while cursor < table_end:
        if len(entries) >= MAX_SECTIONS or cursor + 24 > table_end:
            raise ValueError("Invalid section table record")
        size = struct.unpack_from("<I", data, cursor)[0]
        metadata = data[cursor + 4:cursor + 20]
        name_length = struct.unpack_from("<I", data, cursor + 20)[0]
        cursor += 24
        if name_length > table_end - cursor:
            raise ValueError("Invalid section name length")
        raw_name = data[cursor:cursor + name_length]
        cursor += name_length
        name_padding = data[cursor:cursor + (_align4(name_length) - name_length)]
        cursor += len(name_padding)
        try:
            name = raw_name.decode("utf-8")
        except UnicodeDecodeError:
            name = raw_name.decode("latin-1")
        entries.append({
            "name": name, "raw_name_base64": _b64(raw_name),
            "length": size, "metadata_hex": metadata.hex(),
            "name_padding_hex": name_padding.hex(),
        })
    if cursor != table_end:
        raise ValueError("Section table has trailing bytes")

    # Standard WoT files store zeroes in the 16-byte metadata field and lay
    # sections sequentially from byte 4.  Some writers put an explicit data
    # offset in its first uint32; use that variant only when every offset is
    # plausible and the ranges do not overlap.
    explicit_offsets = [int.from_bytes(bytes.fromhex(x["metadata_hex"])[:4],
                                       "little") for x in entries]
    use_explicit = bool(entries) and explicit_offsets[0] == 4 and all(
        4 <= offset <= table_start and offset % 4 == 0 and
        offset + entry["length"] <= table_start
        for offset, entry in zip(explicit_offsets, entries)
    )
    if use_explicit:
        ordered = sorted(
            (offset, offset + entry["length"])
            for offset, entry in zip(explicit_offsets, entries))
        use_explicit = all(
            ordered[i][1] <= ordered[i + 1][0]
            for i in range(len(ordered) - 1))

    sequential_offset = 4
    for index, entry in enumerate(entries):
        offset = explicit_offsets[index] if use_explicit else sequential_offset
        length = entry["length"]
        if offset + length > table_start:
            raise ValueError("Section exceeds data area: " + entry["name"])
        padding_length = _align4(length) - length
        padding = data[offset + length:offset + length + padding_length]
        if len(padding) != padding_length:
            raise ValueError("Truncated section padding: " + entry["name"])
        entry.update({
            "offset": offset,
            "raw_base64": _b64(data[offset:offset + length]),
            "data_padding_hex": padding.hex(),
        })
        if not use_explicit:
            sequential_offset += length + padding_length
    if not use_explicit and sequential_offset != table_start:
        raise ValueError("Section data and directory do not meet exactly")
    directory_mode = "explicit_offsets" if use_explicit else "sequential"
    for entry in entries:
        entry["directory_mode"] = directory_mode
    return entries, table_start, table_length


def _decode_vertices(raw: bytes) -> dict:
    if len(raw) < 68:
        raise ValueError("Vertex section header is truncated")
    primary = _cstr(raw, 0, 64)
    bpvt = False
    classic_bpvt = False
    if primary.startswith("set3/"):
        secondary = ""
        layout_name = primary
        count_offset, body_offset = 64, 68
    elif primary == "BPVT":
        if len(raw) < 132:
            raise ValueError("BPVT vertex header is truncated")
        secondary = _cstr(raw, 64, 64)
        layout_name = secondary
        count_offset, body_offset = 128, 132
        bpvt = True
        classic_bpvt = True
    elif primary.startswith("BPVT"):
        if len(raw) < 136:
            raise ValueError("BPVT vertex header is truncated")
        secondary = _cstr(raw, 68, 64)
        layout_name = primary
        count_offset, body_offset = 132, 136
        bpvt = True
    else:
        secondary = ""
        layout_name = primary
        count_offset, body_offset = 64, 68

    count = struct.unpack_from("<I", raw, count_offset)[0]
    layout = _vertex_layout(layout_name)
    result = {
        "kind": "vertices", "status": "UNKNOWN",
        "format": primary, "layout_format": layout_name,
        "secondary_format": secondary,
        "count": count, "header_length": body_offset,
        "count_offset": count_offset,
    }
    if layout is None:
        result["reason"] = "Unknown vertex format"
        return result
    stride = layout["stride"]
    if count > MAX_ITEMS or body_offset + count * stride != len(raw):
        result["reason"] = "Vertex payload length does not match verified stride"
        result["expected_stride"] = stride
        result["actual_payload_bytes"] = len(raw) - body_offset
        return result

    records = []
    for index in range(count):
        offset = body_offset + index * stride
        if layout.get("quantized") == "set3_snorm16":
            qx, qy, qz = struct.unpack_from("<3h", raw, offset)
            normal_packed = struct.unpack_from("<I", raw, offset + 8)[0]
            qu, qv = struct.unpack_from("<2h", raw, offset + 12)
            record = {
                "index": index,
                "position": [qx / 32767.0, qy / 32767.0, qz / 32767.0],
                "position_quantized": [qx, qy, qz],
                "position_padding_hex": raw[offset + 6:offset + 8].hex(),
                "normal_packed_u32": normal_packed,
                "normal": _unpack_normal_1010102(normal_packed),
                "uv0": [qu / 32767.0 * 16.0, qv / 32767.0 * 16.0],
                "uv0_quantized": [qu, qv],
            }
            if layout["tangents"]:
                tangent_packed = struct.unpack_from("<I", raw, offset + 16)[0]
                binormal_packed = struct.unpack_from("<I", raw, offset + 20)[0]
                record.update({
                    "tangent_packed_u32": tangent_packed,
                    "binormal_packed_u32": binormal_packed,
                    "tangent": _unpack_normal_1010102(tangent_packed),
                    "binormal": _unpack_normal_1010102(binormal_packed),
                })
            records.append(record)
            continue

        if layout.get("classic_bpvt"):
            x, y, z = struct.unpack_from("<3f", raw, offset)
            normal_packed = struct.unpack_from("<I", raw, offset + 12)[0]
            u_half, v_half = struct.unpack_from("<2e", raw, offset + 16)
            record = {
                "index": index, "position": [x, y, z],
                "normal": _unpack_normal_101010(normal_packed),
                "normal_packed_u32": normal_packed,
                "uv0": [u_half, v_half],
                "uv0_half": [u_half, v_half],
                "trailing_hex": raw[
                    offset + (28 if layout["tangents"] else 20):
                    offset + stride
                ].hex(),
            }
            if layout["tangents"]:
                tangent_packed = struct.unpack_from("<I", raw, offset + 20)[0]
                binormal_packed = struct.unpack_from("<I", raw, offset + 24)[0]
                record.update({
                    "tangent_packed_u32": tangent_packed,
                    "binormal_packed_u32": binormal_packed,
                    "tangent": _unpack_normal_101010(tangent_packed),
                    "binormal": _unpack_normal_101010(binormal_packed),
                })
            records.append(record)
            continue

        x, y, z = struct.unpack_from("<3f", raw, offset)
        cursor = offset + 12
        if layout["real_normals"]:
            normal = list(struct.unpack_from("<3f", raw, cursor))
            normal_packed = None
            cursor += 12
        else:
            normal_packed = struct.unpack_from("<I", raw, cursor)[0]
            normal = (_unpack_normal_bpvt(normal_packed) if bpvt
                      else _unpack_normal_101010(normal_packed))
            cursor += 4
        uv0 = list(struct.unpack_from("<2f", raw, cursor))
        cursor += 8
        record = {
            "index": index, "position": [x, y, z],
            "normal": normal, "normal_packed_u32": normal_packed,
            "uv0": uv0,
        }
        if layout["uv_sets"] == 2:
            record["uv1"] = list(struct.unpack_from("<2f", raw, cursor))
            cursor += 8
        if layout["bones"]:
            record["bone_indices"] = list(struct.unpack_from("<4B", raw, cursor))
            cursor += 4
            weights = list(struct.unpack_from("<4B", raw, cursor))
            cursor += 4
            record["bone_weights_u8"] = weights
            record["bone_weights"] = [value / 255.0 for value in weights]
        if layout["tangents"]:
            tangent_packed = struct.unpack_from("<I", raw, cursor)[0]
            cursor += 4
            binormal_packed = struct.unpack_from("<I", raw, cursor)[0]
            cursor += 4
            record["tangent_packed_u32"] = tangent_packed
            record["binormal_packed_u32"] = binormal_packed
            unpack = _unpack_normal_bpvt if bpvt else _unpack_normal_101010
            record["tangent"] = unpack(tangent_packed)
            record["binormal"] = unpack(binormal_packed)
        if cursor != offset + stride:
            raise ValueError("Vertex layout parser did not consume the full record")
        records.append(record)

    result.update({
        "status": "decoded", "stride": stride, "layout": layout,
        "records": records,
    })
    if layout.get("quantized"):
        result["position_scale"] = None
    return result


def _decode_indices(raw: bytes) -> dict:
    if len(raw) < 72:
        raise ValueError("Index section header is truncated")
    format_name = _cstr(raw, 0, 64)
    if format_name not in ("list", "list16", "list32"):
        return {
            "kind": "indices", "status": "UNKNOWN",
            "format": format_name, "reason": "Unknown index format",
        }
    count, = struct.unpack_from("<I", raw, 64)
    group_count, = struct.unpack_from("<H", raw, 68)
    reserved = raw[70:72]
    width = 4 if format_name == "list32" else 2
    group_offset = 72 + count * width
    expected = group_offset + group_count * 16
    if count > MAX_ITEMS or group_count > MAX_ITEMS or expected > len(raw):
        raise ValueError("Index/group payload exceeds section")
    if count % 3:
        return {
            "kind": "indices", "status": "UNKNOWN",
            "format": format_name, "reason": "Index count is not divisible by 3",
        }
    code = "I" if width == 4 else "H"
    indices = list(struct.unpack_from("<%d%s" % (count, code), raw, 72)) if count else []
    groups = []
    for index in range(group_count):
        start_index, primitive_count, start_vertex, vertex_count = (
            struct.unpack_from("<4I", raw, group_offset + index * 16))
        groups.append({
            "index": index, "start_index": start_index,
            "primitive_count": primitive_count,
            "start_vertex": start_vertex, "vertex_count": vertex_count,
        })
    return {
        "kind": "indices", "status": "decoded", "format": format_name,
        "index_width": width, "index_count": count,
        "triangle_count": count // 3, "group_count": group_count,
        "reserved_header_hex": reserved.hex(),
        "indices": indices,
        "triangles": [indices[i:i + 3] for i in range(0, count, 3)],
        "groups": groups,
    }


def _section_kind(name: str):
    lowered = name.lower()
    suffixes = (
        (".vertices", "vertices"), (".indices", "indices"),
        (".uv2", "uv2"), (".uvs2", "uv2"),
        (".uv1", "uv2"), (".uvs1", "uv2"),
        (".colour2", "colour"), (".colours2", "colour"),
        (".color2", "colour"), (".colors2", "colour"),
        (".colour", "colour"), (".colours", "colour"),
        (".color", "colour"), (".colors", "colour"),
        (".uvb", "uv2"), (".uvsb", "uv2"),
        (".uv", "uv2"), (".uvs", "uv2"),
    )
    if lowered in ("vertices", "vertex"):
        return "", "vertices"
    if lowered in ("indices", "index"):
        return "", "indices"
    if lowered in ("uv2", "uvs2"):
        return "", "uv2"
    if lowered in ("colour", "color", "colours", "colors"):
        return "", "colour"
    for suffix, kind in suffixes:
        if lowered.endswith(suffix):
            return name[:-len(suffix)], kind
    return None, None


def _decode_stream(raw: bytes, kind: str) -> dict:
    if len(raw) < 68:
        raise ValueError("Vertex sidecar stream header is truncated")
    primary = _cstr(raw, 0, 64)
    if primary.startswith("BPVS"):
        secondary = _cstr(raw, 64, 64)
        count_offset, body_offset = 128, 132
        if kind == "uv2":
            if secondary == "set3/uv2pc":
                stride, encoding = 4, "float16"
            elif secondary in ("uv2", "set3/uv2"):
                stride, encoding = 8, "float32"
            else:
                return {
                    "kind": kind, "status": "UNKNOWN",
                    "format": primary, "secondary_format": secondary,
                    "reason": "Unknown BPVS UV2 subformat",
                }
        else:
            if secondary not in ("set3/colourpc", "colour", "set3/colour"):
                return {
                    "kind": kind, "status": "UNKNOWN",
                    "format": primary, "secondary_format": secondary,
                    "reason": "Unknown BPVS colour subformat",
                }
            stride, encoding = 4, "bgra8"
    else:
        secondary = ""
        count_offset, body_offset = 64, 68
        count = struct.unpack_from("<I", raw, count_offset)[0]
        payload_length = len(raw) - body_offset
        stride = payload_length // count if count else 0
        if kind == "uv2" and stride in (4, 8):
            encoding = "float16" if stride == 4 else "float32"
        elif kind == "colour" and stride == 4:
            encoding = "bgra8"
        else:
            return {
                "kind": kind, "status": "UNKNOWN", "format": primary,
                "reason": "Unknown legacy stream layout",
                "count": count, "payload_bytes": payload_length,
            }

    count = struct.unpack_from("<I", raw, count_offset)[0]
    if count > MAX_ITEMS or body_offset + count * stride != len(raw):
        raise ValueError("Sidecar stream count does not match payload length")
    values = []
    if kind == "uv2":
        for index in range(count):
            offset = body_offset + index * stride
            if encoding == "float16":
                value = struct.unpack_from("<2e", raw, offset)
            else:
                value = struct.unpack_from("<2f", raw, offset)
            values.append([float(value[0]), float(value[1])])
    else:
        for index in range(count):
            b, g, r, a = struct.unpack_from("<4B", raw, body_offset + index * 4)
            values.append([r, g, b, a])
    return {
        "kind": kind, "status": "decoded", "format": primary,
        "secondary_format": secondary, "count": count,
        "header_length": body_offset, "count_offset": count_offset,
        "stride": stride, "encoding": encoding, "values": values,
    }


def _encode_stream(decoded: dict, original: bytes) -> bytes:
    if decoded.get("status") != "decoded":
        raise ValueError("Cannot edit an unknown vertex sidecar stream")
    values = decoded.get("values")
    if not isinstance(values, list) or len(values) > MAX_ITEMS:
        raise ValueError("Sidecar values must be a bounded list")
    output = bytearray(original[:int(decoded["header_length"])])
    struct.pack_into("<I", output, int(decoded["count_offset"]), len(values))
    kind, encoding = decoded["kind"], decoded["encoding"]
    for index, value in enumerate(values):
        if kind == "uv2":
            if not isinstance(value, (list, tuple)) or len(value) != 2:
                raise ValueError("UV2 value %d must have two components" % index)
            code = "<2e" if encoding == "float16" else "<2f"
            output.extend(struct.pack(code, float(value[0]), float(value[1])))
        elif kind == "colour":
            if not isinstance(value, (list, tuple)) or len(value) != 4:
                raise ValueError("Colour value %d must have RGBA components" % index)
            r, g, b, a = [max(0, min(255, int(x))) for x in value]
            output.extend(struct.pack("<4B", b, g, r, a))
        else:
            raise ValueError("Unsupported sidecar stream kind: %s" % kind)
    if len(output) != int(decoded["header_length"]) + len(values) * int(decoded["stride"]):
        raise ValueError("Rebuilt sidecar stream does not match its declared stride")
    return bytes(output)


def _decode_section(raw: bytes, name: str) -> dict:
    base, kind = _section_kind(name)
    if kind == "vertices":
        result = _decode_vertices(raw)
    elif kind == "indices":
        result = _decode_indices(raw)
    elif kind in ("uv2", "colour"):
        result = _decode_stream(raw, kind)
    else:
        result = {"kind": "unknown", "status": "UNKNOWN"}
    result["section_base"] = base
    return result


def decode_bytes(data: bytes) -> dict:
    raw = bytes(data)
    entries, table_start, table_length = parse_directory(raw)
    sections = []
    for entry in entries:
        payload = _unb64(entry["raw_base64"])
        decoded = _decode_section(payload, entry["name"])
        section = dict(entry)
        section["decoded"] = decoded
        section["sha256"] = hashlib.sha256(payload).hexdigest()
        sections.append(section)

    groups = {}
    for section in sections:
        base, kind = _section_kind(section["name"])
        if kind is None:
            continue
        groups.setdefault(base, {})[kind] = section["name"]
    primitive_groups = []
    for base, mapping in groups.items():
        primitive_groups.append({
            "name": base, "sections": dict(mapping),
            "complete": "vertices" in mapping and "indices" in mapping,
        })
    primitive_groups.sort(key=lambda item: item["name"].casefold())

    return {
        "format": "BigWorld/WoT primitives_processed",
        "schema_version": 2,
        "resource_extension": ".primitives_processed",
        "source_size": len(raw),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "section_table": {
            "offset": table_start, "length": table_length,
            "trailer_u32": table_length,
            "directory_mode": (
                entries[0].get("directory_mode", "sequential")
                if entries else "sequential"
            ),
        },
        "section_count": len(sections),
        "sections": sections,
        "primitive_groups": primitive_groups,
        "preservation": (
            "Every original section payload, table metadata, name padding, "
            "and data padding is retained. Unknown layouts are not guessed."
        ),
    }


def _encode_vertices(decoded: dict, original: bytes) -> bytes:
    if decoded.get("status") != "decoded":
        raise ValueError("Cannot edit an unknown vertex layout")
    layout = decoded["layout"]
    bpvt = layout["bpvt"]
    header_length = int(decoded["header_length"])
    count_offset = int(decoded["count_offset"])
    records = decoded.get("records")
    if not isinstance(records, list) or len(records) > MAX_ITEMS:
        raise ValueError("Vertex records must be a bounded list")
    header = bytearray(original[:header_length])
    struct.pack_into("<I", header, count_offset, len(records))
    output = bytearray(header)

    if layout.get("quantized") == "set3_snorm16":
        scale = decoded.get("position_scale")
        for index, record in enumerate(records):
            position = record.get("position")
            quantized = record.get("position_quantized")
            if not isinstance(position, (list, tuple)) or len(position) != 3:
                raise ValueError("Vertex %d needs a three-component position" % index)
            if scale and len(scale) == 3:
                original_position = (
                    [int(quantized[i]) / 32767.0 * float(scale[i])
                     for i in range(3)] if quantized else None)
                if original_position and _sequence_close(position, original_position):
                    qpos = [int(x) for x in quantized]
                else:
                    qpos = [
                        max(-32767, min(32767, int(round(
                            float(position[i]) / float(scale[i]) * 32767.0))))
                        if float(scale[i]) else 0
                        for i in range(3)
                    ]
            else:
                original_position = (
                    [int(quantized[i]) / 32767.0 for i in range(3)]
                    if quantized else None)
                if not original_position or not _sequence_close(position, original_position):
                    raise ValueError(
                        "Quantized set3 positions need .visual_processed boundingBox scale")
                qpos = [int(x) for x in quantized]
            output.extend(struct.pack("<3h", *qpos))
            position_padding = bytes.fromhex(
                record.get("position_padding_hex", "0000"))
            output.extend(position_padding if len(position_padding) == 2 else b"\x00\x00")

            normal_packed = record.get("normal_packed_u32")
            normal = record.get("normal")
            if (normal_packed is None or
                    not _normal_close(normal, _unpack_normal_1010102(int(normal_packed)))):
                if not isinstance(normal, (list, tuple)) or len(normal) != 3:
                    raise ValueError("Vertex %d needs a three-component normal" % index)
                normal_packed = _pack_normal_1010102(normal)
            output.extend(struct.pack("<I", int(normal_packed) & 0xffffffff))

            uv = record.get("uv0")
            uv_quantized = record.get("uv0_quantized")
            if not isinstance(uv, (list, tuple)) or len(uv) != 2:
                raise ValueError("Vertex %d needs a two-component uv0" % index)
            original_uv = (
                [int(uv_quantized[i]) / 32767.0 * 16.0 for i in range(2)]
                if uv_quantized else None)
            if original_uv and _sequence_close(uv, original_uv):
                quv = [int(x) for x in uv_quantized]
            else:
                quv = [
                    max(-32767, min(32767, int(round(
                        float(component) / 16.0 * 32767.0))))
                    for component in uv
                ]
            output.extend(struct.pack("<2h", *quv))

            if layout["tangents"]:
                for label, packed_key, vector_key in (
                        ("tangent", "tangent_packed_u32", "tangent"),
                        ("binormal", "binormal_packed_u32", "binormal")):
                    packed = record.get(packed_key)
                    vector = record.get(vector_key)
                    if (packed is None or
                            not _normal_close(vector, _unpack_normal_1010102(int(packed)))):
                        if not isinstance(vector, (list, tuple)) or len(vector) != 3:
                            raise ValueError("Vertex %d needs a three-component %s" %
                                             (index, label))
                        packed = _pack_normal_1010102(vector)
                    output.extend(struct.pack("<I", int(packed) & 0xffffffff))
        if len(output) != header_length + len(records) * layout["stride"]:
            raise ValueError("Rebuilt set3 vertex data does not match its stride")
        return bytes(output)

    if layout.get("classic_bpvt"):
        for index, record in enumerate(records):
            position = record.get("position")
            if not isinstance(position, (list, tuple)) or len(position) != 3:
                raise ValueError("Vertex %d needs a three-component position" % index)
            output.extend(struct.pack("<3f", *(float(x) for x in position)))
            normal_packed = record.get("normal_packed_u32")
            normal = record.get("normal")
            if (normal_packed is None or
                    not _normal_close(normal, _unpack_normal_101010(int(normal_packed)))):
                if not isinstance(normal, (list, tuple)) or len(normal) != 3:
                    raise ValueError("Vertex %d needs a three-component normal" % index)
                normal_packed = _pack_normal_101010(normal)
            output.extend(struct.pack("<I", int(normal_packed) & 0xffffffff))
            uv = record.get("uv0")
            if not isinstance(uv, (list, tuple)) or len(uv) != 2:
                raise ValueError("Vertex %d needs a two-component uv0" % index)
            output.extend(struct.pack("<2e", *(float(x) for x in uv)))
            if layout["tangents"]:
                for label, packed_key, vector_key in (
                        ("tangent", "tangent_packed_u32", "tangent"),
                        ("binormal", "binormal_packed_u32", "binormal")):
                    packed = record.get(packed_key)
                    vector = record.get(vector_key)
                    if (packed is None or
                            not _normal_close(vector, _unpack_normal_101010(int(packed)))):
                        if not isinstance(vector, (list, tuple)) or len(vector) != 3:
                            raise ValueError("Vertex %d needs a three-component %s" %
                                             (index, label))
                        packed = _pack_normal_101010(vector)
                    output.extend(struct.pack("<I", int(packed) & 0xffffffff))
            trailing = bytes.fromhex(record.get("trailing_hex", ""))
            required_padding = layout["stride"] - (
                12 + 4 + 4 + (8 if layout["tangents"] else 0))
            if len(trailing) != required_padding:
                trailing = b"\x00" * required_padding
            output.extend(trailing)
        if len(output) != header_length + len(records) * layout["stride"]:
            raise ValueError("Rebuilt classic BPVT data does not match its stride")
        return bytes(output)

    pack_normal = _pack_normal_bpvt if bpvt else _pack_normal_101010
    unpack_normal = _unpack_normal_bpvt if bpvt else _unpack_normal_101010
    for index, record in enumerate(records):
        position = record.get("position")
        if not isinstance(position, (list, tuple)) or len(position) != 3:
            raise ValueError("Vertex %d needs a three-component position" % index)
        output.extend(struct.pack("<3f", *(float(x) for x in position)))

        if layout["real_normals"]:
            normal = record.get("normal")
            if not isinstance(normal, (list, tuple)) or len(normal) != 3:
                raise ValueError("Vertex %d needs a three-component normal" % index)
            output.extend(struct.pack("<3f", *(float(x) for x in normal)))
        else:
            packed = record.get("normal_packed_u32")
            normal = record.get("normal")
            if (packed is None or not _normal_close(normal, unpack_normal(int(packed)))):
                if not isinstance(normal, (list, tuple)) or len(normal) != 3:
                    raise ValueError("Vertex %d needs a three-component normal" % index)
                packed = pack_normal(normal)
            output.extend(struct.pack("<I", int(packed) & 0xffffffff))

        uv0 = record.get("uv0")
        if not isinstance(uv0, (list, tuple)) or len(uv0) != 2:
            raise ValueError("Vertex %d needs a two-component uv0" % index)
        output.extend(struct.pack("<2f", *(float(x) for x in uv0)))

        if layout["uv_sets"] == 2:
            uv1 = record.get("uv1")
            if not isinstance(uv1, (list, tuple)) or len(uv1) != 2:
                raise ValueError("Vertex %d needs a two-component uv1" % index)
            output.extend(struct.pack("<2f", *(float(x) for x in uv1)))

        if layout["bones"]:
            bone_indices = record.get("bone_indices")
            if not isinstance(bone_indices, (list, tuple)) or len(bone_indices) != 4:
                raise ValueError("Vertex %d needs four bone indices" % index)
            output.extend(struct.pack("<4B", *(int(x) for x in bone_indices)))
            weights = record.get("bone_weights_u8")
            floats = record.get("bone_weights")
            if isinstance(floats, (list, tuple)) and len(floats) == 4:
                encoded_floats = [max(0, min(255, int(round(float(x) * 255.0))))
                                  for x in floats]
                if weights is None or encoded_floats != [int(x) for x in weights]:
                    weights = encoded_floats
            if weights is None or len(weights) != 4:
                raise ValueError("Vertex %d needs four byte bone weights" % index)
            output.extend(struct.pack("<4B", *(int(x) for x in weights)))

        if layout["tangents"]:
            for label, packed_key, vector_key in (
                    ("tangent", "tangent_packed_u32", "tangent"),
                    ("binormal", "binormal_packed_u32", "binormal")):
                packed = record.get(packed_key)
                vector = record.get(vector_key)
                if packed is None or not _normal_close(vector, unpack_normal(int(packed))):
                    if not isinstance(vector, (list, tuple)) or len(vector) != 3:
                        raise ValueError("Vertex %d needs a three-component %s" %
                                         (index, label))
                    packed = pack_normal(vector)
                output.extend(struct.pack("<I", int(packed) & 0xffffffff))

    expected_stride = int(layout["stride"])
    if len(output) != header_length + len(records) * expected_stride:
        raise ValueError("Rebuilt vertex data does not match its declared stride")
    return bytes(output)


def _encode_indices(decoded: dict, original: bytes) -> bytes:
    if decoded.get("status") != "decoded":
        raise ValueError("Cannot edit an unknown index layout")
    format_name = decoded.get("format")
    width = 4 if format_name == "list32" else 2
    indices = decoded.get("indices")
    groups = decoded.get("groups")
    if not isinstance(indices, list) or len(indices) > MAX_ITEMS:
        raise ValueError("Indices must be a bounded list")
    if len(indices) % 3:
        raise ValueError("Triangle index count must be divisible by three")
    if not isinstance(groups, list) or len(groups) > MAX_ITEMS:
        raise ValueError("Primitive groups must be a bounded list")
    output = bytearray(original[:72])
    encoded_format = format_name.encode("ascii")
    if len(encoded_format) > 64:
        raise ValueError("Index format name exceeds 64 bytes")
    output[:64] = encoded_format.ljust(64, b"\x00")
    struct.pack_into("<I", output, 64, len(indices))
    struct.pack_into("<H", output, 68, len(groups))
    code = "I" if width == 4 else "H"
    try:
        if indices:
            output.extend(struct.pack("<%d%s" % (len(indices), code),
                                      *(int(value) for value in indices)))
        for group in groups:
            output.extend(struct.pack(
                "<4I", int(group["start_index"]),
                int(group["primitive_count"]), int(group["start_vertex"]),
                int(group["vertex_count"])))
    except (KeyError, TypeError, ValueError, struct.error) as exc:
        raise ValueError("Invalid index/group data: %s" % exc) from exc
    return bytes(output)


def encode_document(document: dict) -> bytes:
    if document.get("format") != "BigWorld/WoT primitives_processed":
        raise ValueError("Not a .primitives_processed document")
    sections = document.get("sections")
    if not isinstance(sections, list) or len(sections) > MAX_SECTIONS:
        raise ValueError("Invalid section list")
    payloads = []
    entries = []
    directory_mode = document.get("section_table", {}).get(
        "directory_mode", "sequential")

    for section in sections:
        raw = _unb64(section.get("raw_base64", ""))
        decoded = section.get("decoded")
        if isinstance(decoded, dict):
            original_decoded = _decode_section(raw, section.get("name", ""))
            if decoded != original_decoded:
                kind = decoded.get("kind")
                if kind == "vertices":
                    raw = _encode_vertices(decoded, raw)
                elif kind == "indices":
                    raw = _encode_indices(decoded, raw)
                elif kind in ("uv2", "colour"):
                    raw = _encode_stream(decoded, raw)
                else:
                    raise ValueError(
                        "Edited section %s has no verified encoder" %
                        section.get("name", ""))
        name = str(section.get("name", ""))
        if not name or "\x00" in name:
            raise ValueError("Section name must be non-empty and contain no NUL")
        raw_name = _unb64(section.get("raw_name_base64", "")) or name.encode("utf-8")
        try:
            decoded_raw_name = raw_name.decode("utf-8")
        except UnicodeDecodeError:
            decoded_raw_name = raw_name.decode("latin-1")
        if decoded_raw_name != name:
            raw_name = name.encode("utf-8")
        metadata = bytes.fromhex(section.get("metadata_hex", ""))
        if len(metadata) != 16:
            raise ValueError("Section metadata must contain exactly 16 bytes")
        padding_length = _align4(len(raw)) - len(raw)
        old_padding = bytes.fromhex(section.get("data_padding_hex", ""))
        data_padding = (
            old_padding if len(old_padding) == padding_length
            else b"\x00" * padding_length
        )
        name_padding_length = _align4(len(raw_name)) - len(raw_name)
        old_name_padding = bytes.fromhex(section.get("name_padding_hex", ""))
        name_padding = (old_name_padding if len(old_name_padding) == name_padding_length
                        else b"\x00" * name_padding_length)
        payloads.append((raw, data_padding))
        entries.append((len(raw), metadata, raw_name, name_padding))

    output = bytearray(MAGIC)
    offsets = []
    for raw, padding in payloads:
        offsets.append(len(output))
        output.extend(raw)
        output.extend(padding)

    table = bytearray()
    for index, (size, metadata, name, name_padding) in enumerate(entries):
        if directory_mode == "explicit_offsets":
            metadata = struct.pack("<I", offsets[index]) + metadata[4:]
        table.extend(struct.pack("<I", size))
        table.extend(metadata)
        table.extend(struct.pack("<I", len(name)))
        table.extend(name)
        table.extend(name_padding)
    output.extend(table)
    output.extend(struct.pack("<I", len(table)))
    return bytes(output)


def stats(document: dict) -> dict:
    result = {
        "section_count": len(document.get("sections", [])),
        "vertices": 0, "triangles": 0, "groups": 0,
        "unknown_sections": 0, "decoded_sections": 0,
    }
    for section in document.get("sections", []):
        decoded = section.get("decoded", {})
        if decoded.get("status") != "decoded":
            result["unknown_sections"] += 1
            continue
        result["decoded_sections"] += 1
        if decoded.get("kind") == "vertices":
            result["vertices"] += int(decoded.get("count", 0))
        elif decoded.get("kind") == "indices":
            result["triangles"] += int(decoded.get("triangle_count", 0))
            result["groups"] += int(decoded.get("group_count", 0))
    return result


def validate_document(document: dict) -> dict:
    errors = []
    warnings = []
    section_map = {item.get("name"): item for item in document.get("sections", [])}
    for group in document.get("primitive_groups", []):
        mapping = group.get("sections", {})
        vertices = section_map.get(mapping.get("vertices"), {})
        indices = section_map.get(mapping.get("indices"), {})
        vdoc = vertices.get("decoded", {})
        idoc = indices.get("decoded", {})
        if (group.get("complete") and vdoc.get("status") == "decoded" and
                idoc.get("status") == "decoded"):
            count = int(vdoc.get("count", 0))
            for stream_kind in ("uv2", "colour"):
                stream_name = group.get("sections", {}).get(stream_kind)
                if stream_name:
                    stream_section = section_map.get(stream_name, {})
                    stream_document = stream_section.get("decoded", {})
                    if stream_document.get("status") == "decoded":
                        if int(stream_document.get("count", -1)) != count:
                            errors.append(
                                "%s: %s stream count does not match vertex count" %
                                (group.get("name") or "(default)", stream_kind))
                    else:
                        warnings.append(
                            "%s: %s stream has an unknown layout; raw data is preserved" %
                            (group.get("name") or "(default)", stream_kind))
            for value in idoc.get("indices", []):
                if value >= count:
                    errors.append(
                        "%s: index %d is outside vertex count %d" %
                        (group.get("name") or "(default)", value, count))
                    break
            for item in idoc.get("groups", []):
                if item["start_index"] + item["primitive_count"] * 3 > idoc["index_count"]:
                    errors.append("%s: primitive group index range is invalid" %
                                  (group.get("name") or "(default)"))
                if item["start_vertex"] + item["vertex_count"] > count:
                    errors.append("%s: primitive group vertex range is invalid" %
                                  (group.get("name") or "(default)"))
        elif not group.get("complete"):
            warnings.append("%s: vertices/indices pair is incomplete" %
                            (group.get("name") or "(default)"))
    return {"valid": not errors, "errors": errors, "warnings": warnings}


def decode_file(path: str | os.PathLike) -> dict:
    return decode_bytes(Path(path).read_bytes())


def _atomic_write(path: str | os.PathLike, data: bytes) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".primitives_", dir=str(destination.parent))
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, destination)
    except Exception:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise


def run_worker(request: dict) -> dict:
    operation = str(request.get("operation", "")).lower()
    source = request.get("input_path")
    destination = request.get("output_path")
    result = {
        "status": "error", "operation": operation,
        "input_path": source, "output_path": destination,
        "code": "WORKER_ERROR", "message": "", "details": {},
    }
    try:
        if operation not in ("decode", "encode", "check", "analyze", "roundtrip"):
            raise ValueError("Unsupported operation: %s" % operation)
        if not source or not os.path.isfile(source):
            raise ValueError("Input file does not exist")
        if operation == "encode":
            with open(source, "r", encoding="utf-8") as stream:
                document = json.load(stream)
            payload = encode_document(document)
            if not destination:
                destination = str(Path(source).with_suffix(".encoded.primitives_processed"))
            if os.path.abspath(destination) == os.path.abspath(source):
                raise ValueError("Output path must not overwrite the input JSON")
            _atomic_write(destination, payload)
            details = {"output_size": len(payload)}
        else:
            if str(source).lower().endswith(".json"):
                with open(source, "r", encoding="utf-8") as stream:
                    document = json.load(stream)
                payload = encode_document(document)
                if operation == "decode":
                    raise ValueError("Input is already typed JSON; use encode/check/analyze")
            else:
                payload = Path(source).read_bytes()
                document = decode_bytes(payload)
            if operation == "decode":
                if not destination:
                    destination = source + ".json"
                if os.path.abspath(destination) == os.path.abspath(source):
                    raise ValueError("Output path must not overwrite the input file")
                temp = str(destination) + ".building"
                with open(temp, "w", encoding="utf-8") as stream:
                    json.dump(document, stream, ensure_ascii=False, indent=2)
                os.replace(temp, destination)
            elif operation == "roundtrip":
                encoded = encode_document(document)
                if not destination:
                    destination = source + ".roundtrip"
                if os.path.abspath(destination) == os.path.abspath(source):
                    raise ValueError("Output path must not overwrite the input file")
                _atomic_write(destination, encoded)
                details = {
                    "byte_identical": None if str(source).lower().endswith(".json")
                    else encoded == payload,
                    "source_size": len(payload), "output_size": len(encoded),
                }
            elif operation == "check":
                details = validate_document(document)
                if not details["valid"]:
                    raise ValueError("; ".join(details["errors"]))
            else:
                details = stats(document)
                details.update(validate_document(document))
        result.update({
            "status": "success", "code": "OK",
            "message": ".primitives_processed %s completed" % operation,
            "output_path": destination, "details": details,
        })
    except Exception as exc:
        result.update({
            "status": "error", "code": "WORKER_ERROR",
            "message": str(exc),
            "details": {"traceback": traceback.format_exc()},
        })
    return result


__all__ = [
    "MAGIC", "VERTEX_FORMATS", "parse_directory", "decode_bytes",
    "decode_file", "encode_document", "stats", "validate_document",
    "run_worker",
]
