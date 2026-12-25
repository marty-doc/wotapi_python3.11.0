# -*- coding: utf-8 -*-
import math

def load_obj_optimized(filepath):
    """
    Быстрый импорт .obj в легкую структуру MeshData для BigWorld/Core (Python 2.7).
    Конвертирует оси (X = -X), разворачивает треугольники, удаляет дубликаты и мусор.
    """
    raw_v = []
    raw_vt = []
    raw_vn = []

    vertices = []
    uvs = []
    normals = []
    vert_map = {}

    mat_triangles = {"default": []}
    current_mat = "default"

    append_v = raw_v.append
    append_vt = raw_vt.append
    append_vn = raw_vn.append
    append_out_v = vertices.append
    append_out_vt = uvs.append
    append_out_vn = normals.append

    with open(filepath, 'r') as f:
        for line in f:
            if not line or line[0] == '#':
                continue
            parts = line.split()
            if not parts:
                continue

            cmd = parts[0]
            if cmd == 'v':
                append_v((-float(parts[1]), float(parts[2]), float(parts[3])))
            elif cmd == 'vt':
                append_vt((float(parts[1]), 1.0 - float(parts[2])))
            elif cmd == 'vn':
                append_vn((-float(parts[1]), float(parts[2]), float(parts[3])))
            elif cmd == 'usemtl':
                current_mat = parts[1] if len(parts) > 1 else "default"
                if current_mat not in mat_triangles:
                    mat_triangles[current_mat] = []
            elif cmd == 'f':
                face_indices = []
                len_v = len(raw_v)
                len_vt = len(raw_vt)
                len_vn = len(raw_vn)

                for token in parts[1:]:
                    sub = token.split('/')
                    vi = int(sub[0])
                    vi = vi - 1 if vi > 0 else len_v + vi

                    vti = -1
                    if len(sub) > 1 and sub[1]:
                        t_idx = int(sub[1])
                        vti = t_idx - 1 if t_idx > 0 else len_vt + t_idx

                    vni = -1
                    if len(sub) > 2 and sub[2]:
                        n_idx = int(sub[2])
                        vni = n_idx - 1 if n_idx > 0 else len_vn + n_idx

                    key = (vi, vti, vni)
                    new_idx = vert_map.get(key)
                    if new_idx is None:
                        new_idx = len(vertices)
                        vert_map[key] = new_idx
                        append_out_v(raw_v[vi])
                        append_out_vt(raw_vt[vti] if vti >= 0 else (0.0, 0.0))
                        append_out_vn(raw_vn[vni] if vni >= 0 else None)

                    face_indices.append(new_idx)

                tri_list = mat_triangles[current_mat]
                v0 = face_indices[0]
                for i in xrange(1, len(face_indices) - 1):
                    v1 = face_indices[i + 1]
                    v2 = face_indices[i]
                    if v0 != v1 and v1 != v2 and v0 != v2:
                        tri_list.extend((v0, v1, v2))

    mat_triangles = {k: v for k, v in mat_triangles.iteritems() if v}

    if any(n is None for n in normals):
        normals = _compute_smooth_normals(vertices, mat_triangles)

    final_indices = []
    groups = []

    for mat_name, tris in mat_triangles.iteritems():
        start_idx = len(final_indices)
        prim_count = len(tris) // 3
        min_v = min(tris)
        max_v = max(tris)
        final_indices.extend(tris)
        groups.append((mat_name, start_idx, prim_count, min_v, max_v - min_v + 1))

    return {
        "vertices": vertices,
        "uvs": uvs,
        "normals": normals,
        "indices": final_indices,
        "groups": groups
    }

def _compute_smooth_normals(vertices, mat_triangles):
    acc = [[0.0, 0.0, 0.0] for _ in xrange(len(vertices))]
    for tris in mat_triangles.itervalues():
        for i in xrange(0, len(tris), 3):
            i0, i1, i2 = tris[i], tris[i+1], tris[i+2]
            v0, v1, v2 = vertices[i0], vertices[i+1], vertices[i+2]
            ux, uy, uz = v1[0] - v0[0], v1[1] - v0[1], v1[2] - v0[2]
            vx, vy, vz = v2[0] - v0[0], v2[1] - v0[1], v2[2] - v0[2]
            nx = uy * vz - uz * vy
            ny = uz * vx - ux * vz
            nz = ux * vy - uy * vx
            for idx in (i0, i1, i2):
                acc[idx][0] += nx
                acc[idx][1] += ny
                acc[idx][2] += nz

    result = []
    for nx, ny, nz in acc:
        length = math.sqrt(nx*nx + ny*ny + nz*nz)
        if length > 1e-8:
            result.append((nx / length, ny / length, nz / length))
        else:
            result.append((0.0, 1.0, 0.0))
    return result
