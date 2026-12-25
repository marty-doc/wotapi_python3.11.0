# -*- coding: utf-8 -*-
import os
import struct
import xml.etree.ElementTree as ET

# Универсальный конвертер форматов моделей WoT (Python 2.7)
# Поддерживает:
# 1. .primitives / .primitives_processed <-> .obj
# 2. .visual <-> .visual_processed (PackedSection 0x62a14e45)
# 3. Оптимизацию существующих моделей клиента под слабые ПК (схлопывание узлов + квантование set3/)

MAGIC_BIN = 0x42a14e65
MAGIC_PACKED = 0x62a14e45

def align4(v):
    return (v + 3) & ~3

def unpack_snorm_10_10_10_2(packed):
    x = packed & 0x3ff
    y = (packed >> 10) & 0x3ff
    z = (packed >> 20) & 0x3ff
    if x >= 512: x -= 1024
    if y >= 512: y -= 1024
    if z >= 512: z -= 1024
    return (x / 511.0, y / 511.0, z / 511.0)

def primitives_to_obj(prim_path, obj_path, bbox_min=(-1.0, -1.0, -1.0), bbox_max=(1.0, 1.0, 1.0)):
    """
    Конвертирует .primitives или .primitives_processed в стандартный .obj.
    Автоматически разворачивает оси из BigWorld (Left-Handed) в OBJ (Right-Handed).
    """
    with open(prim_path, "rb") as f:
        magic, = struct.unpack("<I", f.read(4))
        if magic != MAGIC_BIN:
            raise ValueError("Файл не является BinSection (.primitives)")

        f.seek(-4, os.SEEK_END)
        table_len, = struct.unpack("<I", f.read(4))
        f.seek(-(4 + table_len), os.SEEK_END)
        table = f.read(table_len)

        pos = 0
        offset = 4
        sections = {}
        while pos < table_len:
            blob_len, = struct.unpack_from("<I", table, pos)
            name_len, = struct.unpack_from("<I", table, pos + 20)
            pos += 24
            name = table[pos : pos + name_len].decode("ascii", "ignore")
            pos += align4(name_len)
            sections[name] = (offset, blob_len)
            offset += align4(blob_len)

        v_sec = next((k for k in sections if "vertices" in k), None)
        i_sec = next((k for k in sections if "indices" in k), None)
        if not v_sec or not i_sec:
            raise ValueError("Не найдены секции vertices или indices")

        # Читаем вершины
        v_off, _ = sections[v_sec]
        f.seek(v_off)
        vhdr = f.read(68)
        v_fmt = vhdr[:64].split("\x00", 1)[0]
        v_cnt, = struct.unpack("<I", vhdr[64:68])

        vertices = []
        normals = []
        uvs = []

        ext_x = max(abs(bbox_min[0]), abs(bbox_max[0])) or 1.0
        ext_y = max(abs(bbox_min[1]), abs(bbox_max[1])) or 1.0
        ext_z = max(abs(bbox_min[2]), abs(bbox_max[2])) or 1.0

        if v_fmt.startswith("set3/"):
            stride = 24 if "tb" in v_fmt else 16
            raw = f.read(v_cnt * stride)
            unpacker = struct.Struct("<3h2xI2h")
            for i in xrange(v_cnt):
                qx, qy, qz, p_norm, qu, qv = unpacker.unpack_from(raw, i * stride)
                vx = (qx / 32767.0) * ext_x
                vy = (qy / 32767.0) * ext_y
                vz = (qz / 32767.0) * ext_z
                nx, ny, nz = unpack_snorm_10_10_10_2(p_norm)
                u = (qu / 32767.0) * 16.0
                v = (qv / 32767.0) * 16.0
                # Обратная конвертация осей в OBJ: инвертируем X и ось V
                vertices.append((-vx, vy, vz))
                normals.append((-nx, ny, nz))
                uvs.append((u, 1.0 - v))
        else:
            stride = 48 if "iiiwwtb" in v_fmt else (40 if "tb" in v_fmt else 32)
            raw = f.read(v_cnt * stride)
            unpacker = struct.Struct("<3fI2f")
            for i in xrange(v_cnt):
                vx, vy, vz, p_norm, u, v = unpacker.unpack_from(raw, i * stride)
                nx, ny, nz = unpack_snorm_10_10_10_2(p_norm)
                vertices.append((-vx, vy, vz))
                normals.append((-nx, ny, nz))
                uvs.append((u, 1.0 - v))

        # Читаем индексы
        i_off, _ = sections[i_sec]
        f.seek(i_off)
        ihdr = f.read(72)
        i_fmt = ihdr[:64].split("\x00", 1)[0]
        i_cnt, grp_cnt = struct.unpack("<2I", ihdr[64:72])
        is_32 = ("list32" in i_fmt)
        raw_idx = f.read(i_cnt * (4 if is_32 else 2))
        indices = struct.unpack("<{0}{1}".format(i_cnt, "I" if is_32 else "H"), raw_idx)

        groups = []
        for _ in xrange(grp_cnt):
            groups.append(struct.unpack("<4I", f.read(16)))

    # Записываем в оптимизированный OBJ (6 знаков после запятой)
    with open(obj_path, "w") as out:
        out.write("# Exported from WoT Primitives\n")
        for vx, vy, vz in vertices:
            out.write("v {0:.6f} {1:.6f} {2:.6f}\n".format(vx, vy, vz))
        for u, v in uvs:
            out.write("vt {0:.6f} {1:.6f}\n".format(u, v))
        for nx, ny, nz in normals:
            out.write("vn {0:.6f} {1:.6f} {2:.6f}\n".format(nx, ny, nz))

        for g_idx, (start_i, prim_cnt, _, _) in enumerate(groups):
            out.write("g group_{0}\nusemtl mat_{0}\n".format(g_idx))
            for t in xrange(prim_cnt):
                base = start_i + t * 3
                # Разворачиваем порядок вершин обратно (v0, v2, v1) и +1 для OBJ
                i0 = indices[base] + 1
                i1 = indices[base + 2] + 1
                i2 = indices[base + 1] + 1
                out.write("f {0}/{0}/{0} {1}/{1}/{1} {2}/{2}/{2}\n".format(i0, i1, i2))
