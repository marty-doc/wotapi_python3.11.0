# -*- coding: utf-8 -*-
import os
import sys
import json
import struct
import base64

MAGIC_PRIMITIVES = 0x42A14E65


def align4(val):
    return (val + 3) & ~3


def read_cstr64(buf, offset=0):
    if len(buf) < offset + 64:
        return None
    raw = buf[offset:offset + 64]
    null_pos = raw.find("\x00")
    if null_pos == -1:
        return None
    s = raw[:null_pos]
    if all(32 <= ord(c) < 127 for c in s) and len(s) > 0:
        return s
    return None


def unpack_normal_11_11_10(packed):
    x = packed & 0x7FF
    if x & 0x400:
        x -= 0x800
    y = (packed >> 11) & 0x7FF
    if y & 0x400:
        y -= 0x800
    z = (packed >> 22) & 0x3FF
    if z & 0x200:
        z -= 0x400
    return [round(x / 1023.0, 5), round(y / 1023.0, 5), round(z / 511.0, 5)]


def half_to_float(h):
    s = (h >> 15) & 0x0001
    e = (h >> 10) & 0x001F
    f = h & 0x03FF
    if e == 0:
        if f == 0:
            return -0.0 if s else 0.0
        return (-1.0 if s else 1.0) * (f / 1024.0) * (2.0 ** -14)
    elif e == 31:
        return 0.0
    return round((-1.0 if s else 1.0) * (1.0 + f / 1024.0) * (2.0 ** (e - 15)), 6)


def parse_primitives_to_json(filepath, output_json, dump_raw_dir=None):
    with open(filepath, "rb") as f:
        data = f.read()

    magic = struct.unpack_from("<I", data, 0)[0]
    if magic != MAGIC_PRIMITIVES:
        raise ValueError("Неверная сигнатура файла primitives.")

    idx_len = struct.unpack_from("<I", data, len(data) - 4)[0]
    pos = len(data) - 4 - idx_len
    end_pos = len(data) - 4
    cur_off = 4

    result = {
        "source_file": os.path.basename(filepath),
        "file_size": len(data),
        "sections": {}
    }

    if dump_raw_dir and not os.path.exists(dump_raw_dir):
        os.makedirs(dump_raw_dir)

    while pos < end_pos:
        blob_size, r1, r2, r3, r4, name_len = struct.unpack_from("<6I", data, pos)
        pos += 24
        name = data[pos:pos + name_len]
        pos += align4(name_len)

        sec_buf = data[cur_off:cur_off + blob_size]
        cur_off += align4(blob_size)

        if dump_raw_dir:
            safe_name = name.replace("/", "_").replace("\\", "_")
            with open(os.path.join(dump_raw_dir, safe_name + ".bin"), "wb") as bf:
                bf.write(sec_buf)

        hdr1 = read_cstr64(sec_buf, 0)
        sec_info = {
            "offset": cur_off - align4(blob_size),
            "size": blob_size,
            "header": hdr1
        }

        # Декодируем BPVT вершины полностью
        if hdr1 == "BPVT" and blob_size >= 132:
            sub_fmt = read_cstr64(sec_buf, 64)
            n_verts = struct.unpack_from("<I", sec_buf, 128)[0]
            stride = (blob_size - 132) // n_verts if n_verts > 0 else 0
            verts = []
            for i in range(n_verts):
                off = 132 + i * stride
                x, y, z = struct.unpack_from("<3f", sec_buf, off)
                v_obj = {"pos": [round(x, 6), round(y, 6), round(z, 6)]}
                if stride >= 20:
                    n_p, uh, vh = struct.unpack_from("<I2H", sec_buf, off + 12)
                    v_obj["normal"] = unpack_normal_11_11_10(n_p)
                    v_obj["uv"] = [half_to_float(uh), half_to_float(vh)]
                if "iiiww" in (sub_fmt or "") and stride >= 29:
                    b0, b1, b2, w0, w1 = struct.unpack_from("<5B", sec_buf, off + 20)
                    v_obj["bones"] = [b0, b1, b2]
                    v_obj["weights"] = [w0, w1, max(0, 255 - w0 - w1)]
                verts.append(v_obj)
            sec_info["type"] = "vertices_bpvt"
            sec_info["subformat"] = sub_fmt
            sec_info["count"] = n_verts
            sec_info["vertices"] = verts

        # Декодируем индексы и группы материалов полностью
        elif hdr1 in ("list", "list32") and blob_size >= 72:
            n_idx, n_grp = struct.unpack_from("<2I", sec_buf, 64)
            idx_size = 2 if fmt == "list" else 4
            fmt_char = "<%dH" % n_idx if hdr1 == "list" else "<%dI" % n_idx
            indices = list(struct.unpack_from(fmt_char, sec_buf, 72))
            grp_off = 72 + n_idx * idx_size
            groups = []
            for g in range(n_grp):
                si, np, sv, nv = struct.unpack_from("<4I", sec_buf, grp_off + g * 16)
                groups.append({
                    "startIndex": si,
                    "nPrimitives": np,
                    "startVertex": sv,
                    "nVertices": nv
                })
            sec_info["type"] = "indices"
            sec_info["indices_count"] = n_idx
            sec_info["groups"] = groups
            sec_info["triangles"] = [indices[i:i + 3] for i in range(0, len(indices), 3)]

        # Остальные / неизвестные секции сохраняем в base64 для полного сохранения данных
        else:
            sec_info["type"] = "raw_or_custom"
            sec_info["raw_base64"] = base64.b64encode(sec_buf)

        result["sections"][name] = sec_info

    with open(output_json, "w") as jf:
        json.dump(result, jf, indent=2)
    print("JSON успешно сохранён: %s" % output_json)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python export_primitives_json.py <model.primitives_processed> [output.json] [raw_dir]")
        sys.exit(1)

    in_f = sys.argv[1]
    out_j = sys.argv[2] if len(sys.argv) >= 3 else in_f + ".json"
    raw_d = sys.argv[3] if len(sys.argv) >= 4 else None
    parse_primitives_to_json(in_f, out_j, raw_d)
