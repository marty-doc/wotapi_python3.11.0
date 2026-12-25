# -*- coding: utf-8 -*-
import struct
import math

MAGIC_BIN_SECTION = 0x42a14e65

def align4(val):
    return (val + 3) & ~3

def pack_snorm_10_10_10_2(x, y, z, w=0):
    """Упаковка вектора в R10G10B10A2_SNORM для движка Core"""
    ix = max(-511, min(511, int(round(x * 511.0)))) & 0x3ff
    iy = max(-511, min(511, int(round(y * 511.0)))) & 0x3ff
    iz = max(-511, min(511, int(round(z * 511.0)))) & 0x3ff
    iw = max(-1, min(1, int(w))) & 0x3
    return ix | (iy << 10) | (iz << 20) | (iw << 30)

def optimize_vertex_cache(indices, vertex_count, cache_size=32):
    """Оптимизация порядка треугольников под кэш вершин GPU (алгоритм Форсайта)"""
    num_tris = len(indices) // 3
    if num_tris == 0:
        return indices

    valence = [0] * vertex_count
    adj_tris = [[] for _ in xrange(vertex_count)]
    for t in xrange(num_tris):
        for k in xrange(3):
            v = indices[t * 3 + k]
            valence[v] += 1
            adj_tris[v].append(t)

    cache = []
    emitted = [False] * num_tris
    new_indices = []

    def vertex_score(v):
        if valence[v] == 0:
            return -1.0
        score = 0.0
        if v in cache:
            pos = cache.index(v)
            if pos >= 3:
                score = (1.0 - (pos - 3) / float(cache_size - 3)) ** 1.5
            else:
                score = 0.75
        score += 2.0 * (valence[v] ** -0.5)
        return score

    best_tri = 0
    while len(new_indices) < len(indices):
        if emitted[best_tri]:
            best_tri = emitted.index(False)

        emitted[best_tri] = True
        tri_verts = [indices[best_tri * 3], indices[best_tri * 3 + 1], indices[best_tri * 3 + 2]]
        new_indices.extend(tri_verts)

        for v in tri_verts:
            valence[v] -= 1
            if v in cache:
                cache.remove(v)
            cache.insert(0, v)
        if len(cache) > cache_size:
            cache = cache[:cache_size]

        best_score = -1.0
        next_tri = -1
        for v in cache:
            for t in adj_tris[v]:
                if not emitted[t]:
                    s = (vertex_score(indices[t * 3]) +
                         vertex_score(indices[t * 3 + 1]) +
                         vertex_score(indices[t * 3 + 2]))
                    if s > best_score:
                        best_score = s
                        next_tri = t
        if next_tri != -1:
            best_tri = next_tri

    return new_indices

def compute_tangents_and_binormals(vertices, normals, uvs, indices):
    """Расчет ортогонального тангент-пространства для всех вершин"""
    v_count = len(vertices)
    tan_acc = [[0.0, 0.0, 0.0] for _ in xrange(v_count)]
    bin_acc = [[0.0, 0.0, 0.0] for _ in xrange(v_count)]

    for i in xrange(0, len(indices), 3):
        i0, i1, i2 = indices[i], indices[i+1], indices[i+2]
        v0, v1, v2 = vertices[i0], vertices[i+1], vertices[i+2]
        uv0, uv1, uv2 = uvs[i0], uvs[i+1], uvs[i+2]

        dx1, dy1, dz1 = v1[0] - v0[0], v1[1] - v0[1], v1[2] - v0[2]
        dx2, dy2, dz2 = v2[0] - v0[0], v2[1] - v0[1], v2[2] - v0[2]
        du1, dv1 = uv1[0] - uv0[0], uv1[1] - uv0[1]
        du2, dv2 = uv2[0] - uv0[0], uv2[1] - uv0[1]

        det = du1 * dv2 - du2 * dv1
        if abs(det) < 1e-8:
            continue
        r = 1.0 / det

        tx = (dx1 * dv2 - dx2 * dv1) * r
        ty = (dy1 * dv2 - dy2 * dv1) * r
        tz = (dz1 * dv2 - dz2 * dv1) * r

        bx = (dx2 * du1 - dx1 * du2) * r
        by = (dy2 * du1 - dy1 * du2) * r
        bz = (dz2 * du1 - dz1 * du2) * r

        for idx in (i0, i1, i2):
            tan_acc[idx][0] += tx
            tan_acc[idx][1] += ty
            tan_acc[idx][2] += tz
            bin_acc[idx][0] += bx
            bin_acc[idx][1] += by
            bin_acc[idx][2] += bz

    tangents = []
    binormals = []
    for i in xrange(v_count):
        nx, ny, nz = normals[i]
        tx, ty, tz = tan_acc[i]
        dot = nx * tx + ny * ty + nz * tz
        tx -= nx * dot
        ty -= ny * dot
        tz -= nz * dot
        t_len = math.sqrt(tx*tx + ty*ty + tz*tz)
        if t_len > 1e-8:
            tx, ty, tz = tx / t_len, ty / t_len, tz / t_len
        else:
            tx, ty, tz = 1.0, 0.0, 0.0

        bx, by, bz = bin_acc[i]
        b_len = math.sqrt(bx*bx + by*by + bz*bz)
        if b_len > 1e-8:
            bx, by, bz = bx / b_len, by / b_len, bz / b_len
        else:
            bx, by, bz = 0.0, 1.0, 0.0

        tangents.append((tx, ty, tz))
        binormals.append((bx, by, bz))

    return tangents, binormals

def compute_bounding_box(vertices):
    if not vertices:
        return (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)
    xs = [v[0] for v in vertices]
    ys = [v[1] for v in vertices]
    zs = [v[2] for v in vertices]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))

def save_primitives_processed(filepath, mesh_data, use_normal_map=True):
    """
    Сохранение оптимизированного .primitives_processed (формат set3/ и 16-бит индексы).
    Возвращает (bbox_min, bbox_max) для передачи в io_visual.py.
    """
    vertices = mesh_data["vertices"]
    normals = mesh_data["normals"]
    uvs = mesh_data["uvs"]
    indices = mesh_data["indices"]
    groups = mesh_data["groups"]

    if len(vertices) > 65535:
        raise ValueError("Превышен лимит 65535 вершин для 16-битного буфера! Упростите меш.")

    bbox_min, bbox_max = compute_bounding_box(vertices)
    ext_x = max(abs(bbox_min[0]), abs(bbox_max[0])) or 1.0
    ext_y = max(abs(bbox_min[1]), abs(bbox_max[1])) or 1.0
    ext_z = max(abs(bbox_min[2]), abs(bbox_max[2])) or 1.0

    if use_normal_map:
        tangents, binormals = compute_tangents_and_binormals(vertices, normals, uvs, indices)
        fmt_header = 'set3/xyznuvtb'.ljust(64, '\x00')
        v_buf = bytearray(fmt_header)
        v_buf.extend(struct.pack('<I', len(vertices)))
        packer = struct.Struct('<3h2xI2h2I')

        for i in xrange(len(vertices)):
            vx, vy, vz = vertices[i]
            qx = max(-32767, min(32767, int(round((vx / ext_x) * 32767.0))))
            qy = max(-32767, min(32767, int(round((vy / ext_y) * 32767.0))))
            qz = max(-32767, min(32767, int(round((vz / ext_z) * 32767.0))))
            u, v = uvs[i]
            qu = max(-32767, min(32767, int(round((u / 16.0) * 32767.0))))
            qv = max(-32767, min(32767, int(round((v / 16.0) * 32767.0))))

            v_buf.extend(packer.pack(
                qx, qy, qz,
                pack_snorm_10_10_10_2(*normals[i]),
                qu, qv,
                pack_snorm_10_10_10_2(*tangents[i]),
                pack_snorm_10_10_10_2(*binormals[i])
            ))
    else:
        fmt_header = 'set3/xyznuv'.ljust(64, '\x00')
        v_buf = bytearray(fmt_header)
        v_buf.extend(struct.pack('<I', len(vertices)))
        packer = struct.Struct('<3h2xI2h')

        for i in xrange(len(vertices)):
            vx, vy, vz = vertices[i]
            qx = max(-32767, min(32767, int(round((vx / ext_x) * 32767.0))))
            qy = max(-32767, min(32767, int(round((vy / ext_y) * 32767.0))))
            qz = max(-32767, min(32767, int(round((vz / ext_z) * 32767.0))))
            u, v = uvs[i]
            qu = max(-32767, min(32767, int(round((u / 16.0) * 32767.0))))
            qv = max(-32767, min(32767, int(round((v / 16.0) * 32767.0))))

            v_buf.extend(packer.pack(qx, qy, qz, pack_snorm_10_10_10_2(*normals[i]), qu, qv))

    i_buf = bytearray('list'.ljust(64, '\x00'))
    i_buf.extend(struct.pack('<2I', len(indices), len(groups)))
    i_buf.extend(struct.pack('<{0}H'.format(len(indices)), *indices))
    for _, start_idx, prim_cnt, start_v, v_cnt in groups:
        i_buf.extend(struct.pack('<4I', start_idx, prim_cnt, start_v, v_cnt))

    sections = [('vertices', bytes(v_buf)), ('indices', bytes(i_buf))]
    with open(filepath, 'wb') as f:
        f.write(struct.pack('<I', MAGIC_BIN_SECTION))
        table = bytearray()
        for name, blob in sections:
            f.write(blob)
            pad = align4(len(blob)) - len(blob)
            if pad:
                f.write('\x00' * pad)

            n_bytes = name.encode('ascii')
            n_pad = align4(len(n_bytes)) - len(n_bytes)
            table.extend(struct.pack('<I16xI', len(blob), len(n_bytes)))
            table.extend(n_bytes + ('\x00' * n_pad))

        f.write(table)
        f.write(struct.pack('<I', len(table)))

    return bbox_min, bbox_max
