# -*- coding: utf-8 -*-
import os
import sys
import struct

MAGIC_PRIMITIVES = 0x42A14E65

LEGACY_STRIDES = {
    "xyznuv": 32,
    "xyznuvtb": 40,
    "xyznuviiiww": 37,
    "xyznuviiiwwtb": 45,
    "xyzn": 24,
    "xyz": 12,
    "xyzduv": 24,
}


def align4(val):
    return (val + 3) & ~3


def read_cstr64(buf, offset=0):
    if len(buf) < offset + 64:
        return None
    raw = buf[offset:offset + 64]
    null_pos = raw.find("\x00")
    if null_pos == -1:
        return None
    return raw[:null_pos]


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
    return (x / 1023.0, y / 1023.0, z / 511.0)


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
    return (-1.0 if s else 1.0) * (1.0 + f / 1024.0) * (2.0 ** (e - 15))


def extract_sections(filepath):
    with open(filepath, "rb") as f:
        data = f.read()

    if struct.unpack_from("<I", data, 0)[0] != MAGIC_PRIMITIVES:
        raise ValueError("Файл не является корректным .primitives / .primitives_processed")

    idx_len = struct.unpack_from("<I", data, len(data) - 4)[0]
    pos = len(data) - 4 - idx_len
    end_pos = len(data) - 4
    cur_off = 4

    sections = {}
    while pos < end_pos:
        blob_size, _, _, _, _, name_len = struct.unpack_from("<6I", data, pos)
        pos += 24
        name = data[pos:pos + name_len]
        pos += align4(name_len)
        sections[name] = data[cur_off:cur_off + blob_size]
        cur_off += align4(blob_size)
    return sections


def parse_vertices(buf):
    hdr = read_cstr64(buf, 0)
    verts = []  # (x, y, z, nx, ny, nz, u, v)

    if hdr == "BPVT":
        sub_fmt = read_cstr64(buf, 64)
        n_verts = struct.unpack_from("<I", buf, 128)[0]
        stride = (len(buf) - 132) // n_verts if n_verts > 0 else 0
        for i in range(n_verts):
            off = 132 + i * stride
            x, y, z = struct.unpack_from("<3f", buf, off)
            nx, ny, nz, u, v = 0.0, 1.0, 0.0, 0.0, 0.0
            if stride >= 20:
                n_p, uh, vh = struct.unpack_from("<I2H", buf, off + 12)
                nx, ny, nz = unpack_normal_11_11_10(n_p)
                u, v = half_to_float(uh), 1.0 - half_to_float(vh)  # Инверсия V для OBJ
            verts.append((x, y, z, nx, ny, nz, u, v))
    elif hdr in LEGACY_STRIDES:
        stride = LEGACY_STRIDES[hdr]
        n_verts = struct.unpack_from("<I", buf, 64)[0]
        for i in range(n_verts):
            off = 68 + i * stride
            x, y, z = struct.unpack_from("<3f", buf, off)
            nx, ny, nz, u, v = 0.0, 1.0, 0.0, 0.0, 0.0
            if hdr in ("xyznuv", "xyzn"):
                nx, ny, nz = struct.unpack_from("<3f", buf, off + 12)
                if hdr == "xyznuv":
                    u, v = struct.unpack_from("<2f", buf, off + 24)
                    v = 1.0 - v
            elif hdr in ("xyznuvtb", "xyznuviiiww", "xyznuviiiwwtb"):
                n_p = struct.unpack_from("<I", buf, off + 12)[0]
                nx, ny, nz = unpack_normal_11_11_10(n_p)
                u, v = struct.unpack_from("<2f", buf, off + 16)
                v = 1.0 - v
            verts.append((x, y, z, nx, ny, nz, u, v))
    return verts


def parse_indices(buf):
    hdr = read_cstr64(buf, 0)
    n_idx, n_grp = struct.unpack_from("<2I", buf, 64)
    idx_size = 2 if hdr == "list" else 4
    fmt = "<%dH" % n_idx if hdr == "list" else "<%dI" % n_idx
    indices = struct.unpack_from(fmt, buf, 72)

    grp_off = 72 + n_idx * idx_size
    groups = []
    for g in range(n_grp):
        si, np, sv, nv = struct.unpack_from("<4I", buf, grp_off + g * 16)
        groups.append((si, np, sv, nv))
    return indices, groups


def export_to_obj(primitives_path, obj_path):
    sections = extract_sections(primitives_path)

    # Находим все пары vertices / indices в файле
    vert_keys = [k for k in sections.keys() if k.endswith("vertices")]
    if not vert_keys:
        raise RuntimeError("В файле не найдены секции vertices.")

    obj_lines = [
        "# Exported from BigWorld primitives_processed",
        "# Source: %s" % os.path.basename(primitives_path),
        ""
    ]

    global_v_offset = 1  # В Wavefront OBJ индексация начинается с 1

    for v_key in sorted(vert_keys):
        prefix = v_key[:-len("vertices")]
        i_key = prefix + "indices"
        if i_key not in sections:
            continue

        verts = parse_vertices(sections[v_key])
        indices, groups = parse_indices(sections[i_key])

        mesh_name = prefix.strip("./") or "default_mesh"
        obj_lines.append("o %s" % mesh_name)

        for x, y, z, nx, ny, nz, u, v in verts:
            # Инвертируем X для перевода из левосторонней системы BigWorld в правостороннюю OBJ
            obj_lines.append("v %.6f %.6f %.6f" % (-x, y, z))
            obj_lines.append("vt %.6f %.6f" % (u, v))
            obj_lines.append("vn %.6f %.6f %.6f" % (-nx, ny, nz))

        if not groups:
            groups = [(0, len(indices) // 3, 0, len(verts))]

        for g_idx, (start_idx, n_prims, _, _) in enumerate(groups):
            obj_lines.append("g %s_group_%d" % (mesh_name, g_idx))
            obj_lines.append("usemtl material_%d" % g_idx)
            for t in range(n_prims):
                base = start_idx + t * 3
                i0 = indices[base] + global_v_offset
                i1 = indices[base + 1] + global_v_offset
                i2 = indices[base + 2] + global_v_offset
                # Меняем порядок обхода (i0, i2, i1) из-за зеркалирования оси X
                obj_lines.append("f %d/%d/%d %d/%d/%d %d/%d/%d" % (
                    i0, i0, i0,
                    i2, i2, i2,
                    i1, i1, i1
                ))

        global_v_offset += len(verts)
        obj_lines.append("")

    with open(obj_path, "w") as out_f:
        out_f.write("\n".join(obj_lines))
    print("Модель успешно экспортирована в OBJ: %s" % obj_path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python export_primitives_to_obj.py <model.primitives_processed> [output.obj]")
        sys.exit(1)

    in_p = sys.argv[1]
    out_o = sys.argv[2] if len(sys.argv) >= 3 else in_p + ".obj"
    export_to_obj(in_p, out_o)
