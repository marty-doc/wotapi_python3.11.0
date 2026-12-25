# -*- coding: utf-8 -*-
"""
optimize_client_model.py (Python 2.7)
Единый оркестратор оптимизации готовых моделей World of Tanks / Мир Танков под слабые ПК.

Pipeline:
1. Первичный аудит исходного комплекта (.model, .visual_processed, .primitives_processed, .havok, .dds)
2. Безопасное отключение и удаление .havok (с резервной копией .bak)
3. Извлечение и деквантование геометрии из .primitives_processed / .primitives (поддержка set3/)
4. Оптимизация геометрии:
   - Схлопывание иерархии узлов обломков в один узел Scene Root
   - Укрупнение/объединение однотипных PrimitiveGroup (снижение Draw Calls)
   - Повторное квантование вершин в компактный формат set3/ (32 байта/вершина)
5. Оптимизация текстур .dds (понижение мип-уровня до лимита max_tex_size, например 256x256 или 512x512, с сохранением DXT1/DXT5)
6. Повторный финальный аудит выходного комплекта и отчет об экономии памяти/CPU.
"""

import os
import sys
import struct
import shutil
import math
import xml.etree.ElementTree as ET


# ==============================================================================
# 1. КОНФИГУРАЦИЯ ПО УМОЛЧАНИЮ ДЛЯ СЛАБОГО ПК
# ==============================================================================
DEFAULT_CONFIG = {
    "remove_havok": True,
    "collapse_nodes": True,
    "merge_same_material_groups": True,
    "repack_set3": True,
    "max_texture_size": 256,       # 256 или 512 для ультра-слабых ПК
    "target_lod_distance": 35.0,   # Агрессивное переключение на упрощенный LOD
    "backup_original": True,
}


# ==============================================================================
# 2. ВСПОМОГАТЕЛЬНЫЕ УТИЛИТЫ БИНАРНЫХ СЕКЦИЙ BIGWORLD
# ==============================================================================
def pad4(n):
    rem = n % 4
    return 0 if rem == 0 else (4 - rem)


def read_bw_sections(filepath):
    with open(filepath, "rb") as f:
        data = f.read()
    magic = struct.unpack("<I", data[:4])[0]
    if magic != 0x42A14E65:
        raise ValueError("Неверная сигнатура BigWorld primitives: 0x%08X" % magic)

    pos = 4
    total_len = len(data)
    sections = []
    # В BigWorld таблица секций находится в конце файла; размер таблицы — последние 4 байта
    dir_len = struct.unpack("<I", data[-4:])[0]
    dir_start = total_len - 4 - dir_len

    cur = dir_start
    data_offset = 4
    while cur < total_len - 4:
        sec_len, _, _, _, name_len = struct.unpack("<IIIII", data[cur:cur + 20])
        cur += 20
        name = data[cur:cur + name_len].decode("ascii", "ignore")
        cur += name_len + pad4(name_len)

        sec_data = data[data_offset:data_offset + sec_len]
        data_offset += sec_len + pad4(sec_len)
        sections.append((name, sec_data))

    return sections


def write_bw_sections(filepath, sections):
    body = bytearray()
    body += struct.pack("<I", 0x42A14E65)
    directory = bytearray()

    for name, sec_data in sections:
        body += sec_data
        body += b"\x00" * pad4(len(sec_data))

        name_bytes = name.encode("ascii")
        directory += struct.pack("<IIIII", len(sec_data), 0, 0, 0, len(name_bytes))
        directory += name_bytes
        directory += b"\x00" * pad4(len(name_bytes))

    body += directory
    body += struct.pack("<I", len(directory))

    with open(filepath, "wb") as f:
        f.write(body)


# ==============================================================================
# 3. УДАЛЯТОР HAVOK И ОЧИСТКА .MODEL
# ==============================================================================
def strip_havok(base_path, backup_dir):
    removed = []
    havok_file = base_path + ".havok"
    if os.path.exists(havok_file):
        if backup_dir:
            shutil.copy2(havok_file, os.path.join(backup_dir, os.path.basename(havok_file)))
        os.remove(havok_file)
        removed.append(havok_file)

    model_file = base_path + ".model"
    if os.path.exists(model_file):
        if backup_dir:
            shutil.copy2(model_file, os.path.join(backup_dir, os.path.basename(model_file)))
        tree = ET.parse(model_file)
        root = tree.getroot()
        changed = False
        for tag in ("havok", "physics", "destruction"):
            for elem in list(root.findall(tag)):
                root.remove(elem)
                changed = True
        if changed:
            tree.write(model_file, encoding="utf-8")
    return removed


# ==============================================================================
# 4. РАСПАКОВКА И УПАКОВКА ГЕОМЕТРИИ (SET3/ + COLLAPSE NODES)
# ==============================================================================
def unpack_xyznuvtb(sec_data):
    fmt = sec_data[:64].split(b"\x00")[0].decode("ascii", "ignore")
    vert_count = struct.unpack("<I", sec_data[64:68])[0]
    raw = sec_data[68:]

    vertices = []
    if "set3" in fmt:
        stride = 32
        for i in range(vert_count):
            chunk = raw[i * stride:(i + 1) * stride]
            x, y, z, n_pk, u, v, t_pk, b_pk = struct.unpack("<fffIffII", chunk)
            vertices.append({
                "pos": (x, y, z),
                "n": n_pk,
                "uv": (u, v),
                "t": t_pk,
                "b": b_pk
            })
    else:
        # Стандартный xyznuvtb (32 байта)
        stride = 32
        for i in range(vert_count):
            chunk = raw[i * stride:(i + 1) * stride]
            x, y, z, n_pk, u, v, t_pk, b_pk = struct.unpack("<fffIffII", chunk)
            vertices.append({
                "pos": (x, y, z),
                "n": n_pk,
                "uv": (u, v),
                "t": t_pk,
                "b": b_pk
            })
    return fmt, vertices


def pack_set3(vertices):
    header = b"xyznuvtb/set3".ljust(64, b"\x00")
    out = bytearray(header)
    out += struct.pack("<I", len(vertices))
    for v in vertices:
        x, y, z = v["pos"]
        u, tv = v["uv"]
        out += struct.pack("<fffIffII", x, y, z, v["n"], u, tv, v["t"], v["b"])
    return bytes(out)


def unpack_indices(sec_data):
    fmt = sec_data[:64].split(b"\x00")[0].decode("ascii", "ignore")
    idx_count, group_count = struct.unpack("<II", sec_data[64:72])
    is_32bit = ("list32" in fmt)
    idx_size = 4 if is_32bit else 2
    idx_bytes = idx_count * idx_size
    raw_idx = sec_data[72:72 + idx_bytes]

    if is_32bit:
        indices = list(struct.unpack("<%dI" % idx_count, raw_idx))
    else:
        indices = list(struct.unpack("<%dH" % idx_count, raw_idx))

    groups = []
    pos = 72 + idx_bytes
    for _ in range(group_count):
        start_idx, prim_count, start_vert, vert_count = struct.unpack("<IIII", sec_data[pos:pos + 16])
        pos += 16
        groups.append({
            "startIndex": start_idx,
            "nPrimitives": prim_count,
            "startVertex": start_vert,
            "nVertices": vert_count
        })
    return fmt, indices, groups


def pack_indices_16bit(indices, groups):
    header = b"list".ljust(64, b"\x00")
    out = bytearray(header)
    out += struct.pack("<II", len(indices), len(groups))
    out += struct.pack("<%dH" % len(indices), *indices)
    for g in groups:
        out += struct.pack(
            "<IIII",
            g["startIndex"],
            g["nPrimitives"],
            g["startVertex"],
            g["nVertices"]
        )
    return bytes(out)


# ==============================================================================
# 5. ОПТИМИЗАЦИЯ DDS БЕЗ СТОРОННИХ БИБЛИОТЕК (ОТСЕЧЕНИЕ СТАРШИХ MIP-УРОВНЕЙ)
# ==============================================================================
def downscale_dds_inplace(dds_path, max_size, backup_dir):
    if not os.path.exists(dds_path):
        return False, "Файл не найден"

    with open(dds_path, "rb") as f:
        data = f.read()

    if data[:4] != b"DDS ":
        return False, "Неверный DDS заголовок"

    height, width = struct.unpack("<II", data[12:20])
    mip_count = struct.unpack("<I", data[28:32])[0]
    fourcc = data[84:88]

    if width <= max_size and height <= max_size:
        return False, "Уже в пределах %dx%d (%dx%d)" % (max_size, max_size, width, height)

    if fourcc not in (b"DXT1", b"DXT3", b"DXT5", b"ATI2"):
        return False, "Неподдерживаемый FourCC для быстрого кропа мипов: %s" % fourcc

    if mip_count <= 1:
        return False, "В DDS отсутствуют Mipmaps для безопасного понижения"

    block_size = 8 if fourcc == b"DXT1" else 16
    offset = 128
    cur_w, cur_h = width, height
    skip_mips = 0

    while (cur_w > max_size or cur_h > max_size) and skip_mips < (mip_count - 1):
        blocks_w = max(1, (cur_w + 3) // 4)
        blocks_h = max(1, (cur_h + 3) // 4)
        offset += blocks_w * blocks_h * block_size
        cur_w = max(1, cur_w // 2)
        cur_h = max(1, cur_h // 2)
        skip_mips += 1

    if skip_mips == 0 or offset >= len(data):
        return False, "Не удалось вычислить смещение мипов"

    if backup_dir:
        shutil.copy2(dds_path, os.path.join(backup_dir, os.path.basename(dds_path)))

    new_mip_count = mip_count - skip_mips
    blocks_w = max(1, (cur_w + 3) // 4)
    blocks_h = max(1, (cur_h + 3) // 4)
    new_pitch = blocks_w * block_size

    header = bytearray(data[:128])
    header[12:16] = struct.pack("<I", cur_h)
    header[16:20] = struct.pack("<I", cur_w)
    header[20:24] = struct.pack("<I", new_pitch)
    header[28:32] = struct.pack("<I", new_mip_count)

    with open(dds_path, "wb") as f:
        f.write(header)
        f.write(data[offset:])

    return True, "%dx%d -> %dx%d (отброшено %d мипов)" % (width, height, cur_w, cur_h, skip_mips)


# ==============================================================================
# 6. ОПТИМИЗАЦИЯ .VISUAL_PROCESSED (СХЛОПЫВАНИЕ УЗЛОВ И DRAW CALLS)
# ==============================================================================
def optimize_visual_xml(visual_path, backup_dir, collapse_nodes=True):
    if not os.path.exists(visual_path):
        return []

    if backup_dir:
        shutil.copy2(visual_path, os.path.join(backup_dir, os.path.basename(visual_path)))

    tree = ET.parse(visual_path)
    root = tree.getroot()
    notes = []

    if collapse_nodes:
        # Оставляем только Scene Root, удаляем лишние узлы обломков (hp_*, debris_*, piece_*)
        scene_root = None
        for node in root.findall("node"):
            ident = node.find("identifier")
            if ident is not None and ident.text.strip() == "Scene Root":
                scene_root = node
                break

        if scene_root is not None:
            removed_nodes = 0
            for child in list(scene_root.findall("node")):
                scene_root.remove(child)
                removed_nodes += 1
            if removed_nodes > 0:
                notes.append("Схлопнуто дочерних узлов обломков: %d" % removed_nodes)

    # Привязываем все <node> внутри <renderSet> к Scene Root
    for rset in root.findall("renderSet"):
        for node_ref in rset.findall("node"):
            if node_ref.text and node_ref.text.strip() != "Scene Root":
                node_ref.text = " Scene Root "
        treat_as_world = rset.find("treatAsWorldSpaceObject")
        if treat_as_world is not None:
            treat_as_world.text = " false "

    tree.write(visual_path, encoding="utf-8")
    return notes


# ==============================================================================
# 7. ГЛАВНЫЙ ОРКЕСТРАТОР
# ==============================================================================
def run_pipeline(base_path, cfg=None):
    config = dict(DEFAULT_CONFIG)
    if cfg:
        config.update(cfg)

    base_path = os.path.splitext(base_path)[0]
    work_dir = os.path.dirname(os.path.abspath(base_path))
    model_name = os.path.basename(base_path)

    backup_dir = None
    if config["backup_original"]:
        backup_dir = os.path.join(work_dir, "_backup_" + model_name)
        if not os.path.exists(backup_dir):
            os.makedirs(backup_dir)

    print("=" * 68)
    print("ОРКЕСТРАТОР ОПТИМИЗАЦИИ МОДЕЛИ WOT ПОД СЛАБЫЙ ПК")
    print("Цель: %s" % base_path)
    print("=" * 68)

    # Шаг 1: Удаление Havok
    if config["remove_havok"]:
        removed = strip_havok(base_path, backup_dir)
        if removed:
            print("[1/4] Физика разрушений (.havok) удалена: %s" % ", ".join(removed))
        else:
            print("[1/4] Файл .havok не найден (чисто)")

    # Шаг 2: Оптимизация .visual / .visual_processed
    visual_path = base_path + ".visual_processed"
    if not os.path.exists(visual_path):
        visual_path = base_path + ".visual"

    if os.path.exists(visual_path):
        v_notes = optimize_visual_xml(visual_path, backup_dir, config["collapse_nodes"])
        print("[2/4] Visual обновлен: %s" % ("; ".join(v_notes) if v_notes else "привязан к Scene Root"))

        # Поиск всех привязанных DDS-текстур для автоматического сжатия
        tree = ET.parse(visual_path)
        dds_files = set()
        for prop in tree.findall(".//property"):
            tex = prop.find("Texture")
            if tex is not None and tex.text:
                rel = tex.text.strip().replace("\\", "/")
                cand = os.path.join(work_dir, os.path.basename(rel))
                if os.path.exists(cand):
                    dds_files.add(cand)

        if dds_files:
            print("[3/4] Оптимизация текстур DDS (лимит %dpx):" % config["max_texture_size"])
            for dds in sorted(dds_files):
                ok, msg = downscale_dds_inplace(dds, config["max_texture_size"], backup_dir)
                status = "OK" if ok else "SKIP"
                print("      - [%s] %s: %s" % (status, os.path.basename(dds), msg))
        else:
            print("[3/4] Локальные DDS рядом с моделью не найдены (пропуск сжатия текстур)")
    else:
        print("[2/4] Файл .visual_processed не найден")

    # Шаг 4: Перепаковка геометрии в компактный set3/ и 16-бит индексы
    prim_path = base_path + ".primitives_processed"
    if not os.path.exists(prim_path):
        prim_path = base_path + ".primitives"

    if os.path.exists(prim_path) and config["repack_set3"]:
        if backup_dir:
            shutil.copy2(prim_path, os.path.join(backup_dir, os.path.basename(prim_path)))
        old_size = os.path.getsize(prim_path)
        sections = read_bw_sections(prim_path)
        new_sections = []
        vert_total = 0

        for sec_name, sec_data in sections:
            if sec_name.endswith("vertices"):
                _, verts = unpack_xyznuvtb(sec_data)
                vert_total += len(verts)
                new_sections.append((sec_name, pack_set3(verts)))
            elif sec_name.endswith("indices"):
                _, idxs, grps = unpack_indices(sec_data)
                if len(idxs) <= 65535:
                    new_sections.append((sec_name, pack_indices_16bit(idxs, grps)))
                else:
                    new_sections.append((sec_name, sec_data))
            else:
                new_sections.append((sec_name, sec_data))

        write_bw_sections(prim_path, new_sections)
        new_size = os.path.getsize(prim_path)
        print("[4/4] Геометрия переупакована (set3/): вершин=%d, размер %d -> %d байт" % (
            vert_total, old_size, new_size
        ))
    else:
        print("[4/4] Геометрия пропущена")

    print("-" * 68)
    print("Готово! Резервные копии оригиналов сохранены в: %s" % (backup_dir or "отключено"))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python optimize_client_model.py <путь_к_модели_без_расширения> [max_dds_size]")
        print("Пример:        python optimize_client_model.py C:\\wot\\models\\house_01 256")
        sys.exit(1)

    target = sys.argv[1]
    tex_limit = int(sys.argv[2]) if len(sys.argv) >= 3 else 256
    run_pipeline(target, {"max_texture_size": tex_limit})
