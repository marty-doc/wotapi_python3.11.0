# -*- coding: utf-8 -*-
import os
import sys
import struct
import re

MAGIC_PRIMITIVES = 0x42A14E65
MAGIC_PACKED_XML = 0x62A14E45
MAGIC_BSP2       = 0x32505342  # "BSP2" in little-endian uint32
MAGIC_HAVOK      = "\x57\xE0\xE0\x57\x10\xC0\xC0\x10"

LEGACY_VERTEX_FORMATS = {
    "xyznuv":        (32, "pos(3f), normal(3f), uv(2f)"),
    "xyznuvtb":      (40, "pos(3f), normal_packed(1I), uv(2f), tangent(1I), binormal(1I)"),
    "xyznuviiiww":   (37, "pos(3f), normal_packed(1I), uv(2f), bone_idx(3B), bone_weights(2B)"),
    "xyznuviiiwwtb": (45, "pos(3f), normal_packed(1I), uv(2f), bone_idx(3B), bone_weights(2B), tangent(1I), binormal(1I)"),
    "xyzn":          (24, "pos(3f), normal(3f)"),
    "xyz":           (12, "pos(3f)"),
    "xyzduv":        (24, "pos(3f), diffuse(1I), uv(2f)"),
}

BPVT_VERTEX_FORMATS = {
    "set3/xyznuvpc":        (24, "pos(3f), normal_packed(1I), uv_half(2H)"),
    "set3/xyznuvtbpc":      (32, "pos(3f), normal_packed(1I), uv_half(2H), tangent(1I), binormal(1I)"),
    "set3/xyznuviiiwwpc":   (29, "pos(3f), normal_packed(1I), uv_half(2H), bone_idx(3B), bone_weights(2B)"),
    "set3/xyznuviiiwwtbpc": (37, "pos(3f), normal_packed(1I), uv_half(2H), bone_idx(3B), bone_weights(2B), tangent(1I), binormal(1I)"),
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
        return float("-inf") if s else float("inf") if f == 0 else float("nan")
    return (-1.0 if s else 1.0) * (1.0 + f / 1024.0) * (2.0 ** (e - 15))


def hex_dump(data, max_bytes=128):
    lines = []
    chunk = data[:max_bytes]
    for i in range(0, len(chunk), 16):
        part = chunk[i:i + 16]
        hex_str = " ".join("%02X" % ord(b) for b in part)
        asc_str = "".join(b if 32 <= ord(b) < 127 else "." for b in part)
        lines.append("    %04X: %-47s | %s" % (i, hex_str, asc_str))
    if len(data) > max_bytes:
        lines.append("    ... (показаны первые %d из %d байт)" % (max_bytes, len(data)))
    return "\n".join(lines)


class PrimitivesInspector(object):
    def __init__(self, filepath):
        self.filepath = filepath
        with open(filepath, "rb") as f:
            self.data = f.read()
        self.file_size = len(self.data)
        self.sections = []

    def parse_index_table(self):
        if self.file_size < 12:
            raise ValueError("Файл слишком мал для формата primitives.")

        magic = struct.unpack_from("<I", self.data, 0)[0]
        if magic != MAGIC_PRIMITIVES:
            raise ValueError("Неверная сигнатура файла: 0x%08X (ожидалось 0x%08X)" % (magic, MAGIC_PRIMITIVES))

        index_table_len = struct.unpack_from("<I", self.data, self.file_size - 4)[0]
        index_table_offset = self.file_size - 4 - index_table_len

        if index_table_offset < 4 or index_table_len <= 0:
            raise ValueError("Некорректный размер оглавления: %d" % index_table_len)

        pos = index_table_offset
        end_pos = self.file_size - 4
        current_data_offset = 4

        while pos < end_pos:
            if pos + 24 > end_pos:
                break
            blob_size, r1, r2, r3, r4, name_len = struct.unpack_from("<6I", self.data, pos)
            pos += 24
            name = self.data[pos:pos + name_len]
            pos += align4(name_len)

            sec_bytes = self.data[current_data_offset:current_data_offset + blob_size]
            self.sections.append({
                "name": name,
                "offset": current_data_offset,
                "size": blob_size,
                "reserved": (r1, r2, r3, r4),
                "bytes": sec_bytes
            })
            current_data_offset += align4(blob_size)

    def classify_and_decode(self, sec):
        buf = sec["bytes"]
        size = sec["size"]
        name = sec["name"]

        if size == 0:
            return "EMPTY_SECTION (Пустая секция, 0 байт)", ["    Нет данных."]

        if size >= 5 and struct.unpack_from("<I", buf, 0)[0] == MAGIC_PACKED_XML:
            return "PACKED_SECTION (Вложенный бинарный XML)", self._decode_packed_section_summary(buf)

        if size >= 4 and struct.unpack_from("<I", buf, 0)[0] == MAGIC_BSP2:
            return "BSP2_COLLISION (Двоичное дерево коллизий BigWorld v2)", self._decode_bsp2(buf)

        if size >= 8 and buf[:8] == MAGIC_HAVOK:
            return "HAVOK_PHYSICS (Скомпилированный контейнер Havok Packfile)", [
                "    Сигнатура Havok: 57 E0 E0 57 10 C0 C0 10",
                "    Размер физического блока: %d байт" % size,
                hex_dump(buf, 64)
            ]

        hdr1 = read_cstr64(buf, 0)

        if hdr1 == "BPVT" and size >= 132:
            sub_fmt = read_cstr64(buf, 64) or "<unknown_subformat>"
            return "VERTICES_BPVT (Сжатый буфер вершин: %s)" % sub_fmt, self._decode_bpvt_vertices(buf, sub_fmt)

        if hdr1 and hdr1.startswith("BPVS") and size >= 132:
            sub_fmt = read_cstr64(buf, 64) or "<unknown_stream>"
            return "VERTEX_STREAM_BPVS (Поток %s -> %s)" % (hdr1, sub_fmt), self._decode_bpvs_stream(buf, hdr1, sub_fmt)

        if hdr1 in LEGACY_VERTEX_FORMATS and size >= 68:
            return "VERTICES_LEGACY (Буфер вершин: %s)" % hdr1, self._decode_legacy_vertices(buf, hdr1)

        if hdr1 in ("list", "list32") and size >= 72:
            return "INDICES_BUFFER (Буфер индексов: %s)" % hdr1, self._decode_indices(buf, hdr1)

        if hdr1 in ("uv2", "colour") and size >= 68:
            return "VERTEX_STREAM_LEGACY (Поток: %s)" % hdr1, self._decode_legacy_stream(buf, hdr1)

        stripped = buf.lstrip()
        if stripped.startswith("<") and ">" in stripped[:128]:
            preview = stripped[:512].replace("\r", "")
            return "TEXT_XML (Текстовый XML-блок)", [
                "    Содержимое (первые 512 символов):",
                "    " + preview.replace("\n", "\n    ")
            ]

        return "UNKNOWN_SECTION (Неизвестный формат — выполнен эвристический анализ)", self._analyze_unknown(buf, name)

    def _decode_bpvt_vertices(self, buf, sub_fmt):
        lines = []
        n_verts = struct.unpack_from("<I", buf, 128)[0]
        data_offset = 132
        payload_size = len(buf) - data_offset
        stride = payload_size // n_verts if n_verts > 0 else 0

        info = BPVT_VERTEX_FORMATS.get(sub_fmt, (stride, "Пользовательская/новая упаковка"))
        lines.append("    Подформат: %s" % sub_fmt)
        lines.append("    Структура вершины: %s" % info[1])
        lines.append("    Количество вершин: %d" % n_verts)
        lines.append("    Вычисленный шаг (stride): %d байт (ожидалось: %d байт)" % (stride, info[0]))

        sample_count = min(n_verts, 5)
        if sample_count > 0 and stride >= 12:
            lines.append("    Примеры первых %d вершин:" % sample_count)
            for i in range(sample_count):
                off = data_offset + i * stride
                x, y, z = struct.unpack_from("<3f", buf, off)
                extra = ""
                if stride >= 20:
                    n_packed, u_h, v_h = struct.unpack_from("<I2H", buf, off + 12)
                    nx, ny, nz = unpack_normal_11_11_10(n_packed)
                    u, v = half_to_float(u_h), half_to_float(v_h)
                    extra = " | N=(%.3f, %.3f, %.3f) | UV=(%.4f, %.4f)" % (nx, ny, nz, u, v)
                if "iiiww" in sub_fmt and stride >= 29:
                    b0, b1, b2, w0, w1 = struct.unpack_from("<5B", buf, off + 20)
                    w2 = max(0, 255 - w0 - w1)
                    extra += " | Bones=(%d,%d,%d) Weights=(%d,%d,%d)" % (b0, b1, b2, w0, w1, w2)
                lines.append("      [%d] Pos=(%.4f, %.4f, %.4f)%s" % (i, x, y, z, extra))
        return lines

    def _decode_legacy_vertices(self, buf, fmt):
        lines = []
        n_verts = struct.unpack_from("<I", buf, 64)[0]
        stride, desc = LEGACY_VERTEX_FORMATS[fmt]
        lines.append("    Формат: %s (%s)" % (fmt, desc))
        lines.append("    Количество вершин: %d | Шаг: %d байт" % (n_verts, stride))

        sample_count = min(n_verts, 5)
        if sample_count > 0 and len(buf) >= 68 + sample_count * stride:
            lines.append("    Примеры первых %d вершин:" % sample_count)
            for i in range(sample_count):
                off = 68 + i * stride
                x, y, z = struct.unpack_from("<3f", buf, off)
                lines.append("      [%d] Pos=(%.4f, %.4f, %.4f)" % (i, x, y, z))
        return lines

    def _decode_indices(self, buf, fmt):
        lines = []
        n_indices, n_groups = struct.unpack_from("<2I", buf, 64)
        idx_size = 2 if fmt == "list" else 4
        idx_code = "H" if fmt == "list" else "I"

        lines.append("    Формат индекса: %s (%d байт на индекс)" % (fmt, idx_size))
        lines.append("    Всего индексов: %d (треугольников: %d)" % (n_indices, n_indices // 3))
        lines.append("    Количество Primitive Groups (подгрупп материалов): %d" % n_groups)

        tri_samples = min(n_indices // 3, 5)
        if tri_samples > 0:
            lines.append("    Примеры первых %d треугольников:" % tri_samples)
            for t in range(tri_samples):
                off = 72 + t * 3 * idx_size
                i0, i1, i2 = struct.unpack_from("<3" + idx_code, buf, off)
                lines.append("      Tri[%d]: (%d, %d, %d)" % (t, i0, i1, i2))

        groups_offset = 72 + n_indices * idx_size
        if len(buf) >= groups_offset + n_groups * 16:
            lines.append("    Таблица Primitive Groups:")
            for g in range(n_groups):
                g_off = groups_offset + g * 16
                start_idx, n_prims, start_vert, n_verts = struct.unpack_from("<4I", buf, g_off)
                lines.append("      Group[%d]: startIndex=%d, nPrimitives=%d, startVertex=%d, nVertices=%d" % (
                    g, start_idx, n_prims, start_vert, n_verts
                ))
        return lines

    def _decode_bpvs_stream(self, buf, hdr1, sub_fmt):
        lines = []
        count = struct.unpack_from("<I", buf, 128)[0]
        payload = len(buf) - 132
        stride = payload // count if count > 0 else 0
        lines.append("    Тип потока: %s | Подформат: %s" % (hdr1, sub_fmt))
        lines.append("    Количество элементов: %d | Шаг: %d байт" % (count, stride))

        samples = min(count, 5)
        if samples > 0 and stride > 0:
            lines.append("    Примеры первых %d элементов:" % samples)
            for i in range(samples):
                off = 132 + i * stride
                if "uv2" in hdr1 and stride == 4:
                    uh, vh = struct.unpack_from("<2H", buf, off)
                    lines.append("      [%d] UV2=(%.4f, %.4f)" % (i, half_to_float(uh), half_to_float(vh)))
                elif "uv2" in hdr1 and stride == 8:
                    u, v = struct.unpack_from("<2f", buf, off)
                    lines.append("      [%d] UV2=(%.4f, %.4f)" % (i, u, v))
                elif "colour" in hdr1 and stride == 4:
                    b, g, r, a = struct.unpack_from("<4B", buf, off)
                    lines.append("      [%d] RGBA=(R:%d, G:%d, B:%d, A:%d)" % (i, r, g, b, a))
                else:
                    raw_hex = " ".join("%02X" % ord(c) for c in buf[off:off + stride])
                    lines.append("      [%d] Raw: %s" % (i, raw_hex))
        return lines

    def _decode_legacy_stream(self, buf, hdr1):
        count = struct.unpack_from("<I", buf, 64)[0]
        stride = (len(buf) - 68) // count if count > 0 else 0
        return [
            "    Несжатый поток: %s" % hdr1,
            "    Количество элементов: %d | Шаг: %d байт" % (count, stride)
        ]

    def _decode_bsp2(self, buf):
        lines = []
        if len(buf) < 16:
            return ["    Поврежденный заголовок BSP2"]
        magic, version = struct.unpack_from("<2I", buf, 0)
        lines.append("    Сигнатура: BSP2 | Версия формата: %d" % version)
        lines.append("    Общий размер дерева коллизий: %d байт" % len(buf))
        lines.append("    Дамп заголовка:")
        lines.append(hex_dump(buf, 64))
        return lines

    def _decode_packed_section_summary(self, buf):
        lines = ["    Сигнатура: 0x62A14E45 (PackedSection)"]
        pos = 5
        tags = []
        while pos < len(buf):
            end_str = buf.find("\x00", pos)
            if end_str == -1 or end_str == pos:
                break
            s = buf[pos:end_str]
            if not all(32 <= ord(c) < 127 for c in s):
                break
            tags.append(s)
            pos = end_str + 1
        lines.append("    Найденные имена XML-тегов в словаре (%d шт.): %s" % (
            len(tags), ", ".join(tags) if tags else "<нет>"
        ))
        return lines

    def _analyze_unknown(self, buf, name):
        lines = []
        size = len(buf)
        lines.append("    Имя секции: '%s' | Размер: %d байт (кратно 4: %s)" % (
            name, size, "Да" if size % 4 == 0 else "Нет"
        ))

        possible_hdr = read_cstr64(buf, 0)
        if possible_hdr:
            lines.append("    [Эвристика] Обнаружен 64-байтный ASCII-заголовок: '%s'" % possible_hdr)

        found_strings = re.findall(r"[\x20-\x7E]{4,}", buf[:4096])
        if found_strings:
            lines.append("    [Эвристика] Найденные текстовые строки (первые 10): %s" % ", ".join(found_strings[:10]))

        num_words = min(size // 4, 8)
        if num_words > 0:
            u32_vals = struct.unpack_from("<%dI" % num_words, buf, 0)
            f32_vals = struct.unpack_from("<%df" % num_words, buf, 0)
            lines.append("    [Эвристика] Первые %d слов как uint32:  %s" % (
                num_words, ", ".join(str(x) for x in u32_vals)
            ))
            lines.append("    [Эвристика] Первые %d слов как float32: %s" % (
                num_words, ", ".join("%.4f" % x if abs(x) < 1e6 else "nan/inf" for x in f32_vals)
            ))

        lines.append("    [Hex-дамп начала секции]:")
        lines.append(hex_dump(buf, 128))
        return lines

    def generate_report(self, output_txt_path):
        self.parse_index_table()
        report = []
        report.append("=" * 80)
        report.append("ОТЧЕТ АНАЛИЗА ФАЙЛА BIGWORLD PRIMITIVES")
        report.append("Файл: %s" % self.filepath)
        report.append("Размер файла: %d байт" % self.file_size)
        report.append("Найдено секций: %d" % len(self.sections))
        report.append("=" * 80)
        report.append("")

        report.append("--- СВОДНАЯ ТАБЛИЦА СЕКЦИЙ (INDEX TABLE) ---")
        for idx, sec in enumerate(self.sections):
            report.append("  [%02d] %-30s | Offset: 0x%08X | Size: %8d байт" % (
                idx, sec["name"], sec["offset"], sec["size"]
            ))
        report.append("")

        for idx, sec in enumerate(self.sections):
            sec_type, details = self.classify_and_decode(sec)
            report.append("-" * 80)
            report.append("СЕКЦИЯ #%02d: %s" % (idx, sec["name"]))
            report.append("  Смещение: 0x%08X (%d) | Размер: %d байт" % (
                sec["offset"], sec["offset"], sec["size"]
            ))
            report.append("  Определенный тип: %s" % sec_type)
            report.append("  Детали и декодированные данные:")
            report.extend(details)
            report.append("")

        with open(output_txt_path, "w") as out_f:
            out_f.write("\n".join(report))
        print("Готово! Отчет сохранен в: %s" % output_txt_path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python inspect_primitives.py <путь_к_файлу.primitives_processed> [output.txt]")
        sys.exit(1)

    in_file = sys.argv[1]
    out_file = sys.argv[2] if len(sys.argv) >= 3 else in_file + "_report.txt"

    inspector = PrimitivesInspector(in_file)
    inspector.generate_report(out_file)
