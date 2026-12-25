# -*- coding: utf-8 -*-
import os
import struct

MAGIC_BIN = 0x42a14e65
MAGIC_PACKED = 0x62a14e45

class ModelAuditor(object):
    """
    Аудитор моделей WoT (BigWorld/Core) для выявления узких мест,
    ошибок и возможностей оптимизации под слабые ПК.
    """
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.recommendations = []

    def audit_asset(self, base_path):
        """
        base_path: путь к модели без расширения (например 'res/content/props/house_01')
        """
        self.errors = []
        self.warnings = []
        self.recommendations = []

        model_path = base_path + ".model"
        vis_proc_path = base_path + ".visual_processed"
        vis_xml_path = base_path + ".visual"
        prim_proc_path = base_path + ".primitives_processed"
        prim_legacy_path = base_path + ".primitives"
        havok_path = base_path + ".havok"

        # 1. Проверка наличия .havok
        if os.path.exists(havok_path):
            size_kb = os.path.getsize(havok_path) // 1024
            self.warnings.append("Найден файл физики разрушений .havok ({0} КБ). Нагружает CPU при разрушении.".format(size_kb))
            self.recommendations.append("Запустите havok_cleaner.py для удаления .havok и схлопывания узлов обломков в единый меш.")

        # 2. Проверка форматов геометрии и графа сцены
        if not os.path.exists(prim_proc_path) and os.path.exists(prim_legacy_path):
            self.warnings.append("Используется устаревший несжатый .primitives вместо .primitives_processed.")
            self.recommendations.append("Конвертируйте в .primitives_processed с квантованием set3/ для экономии 50% VRAM.")

        if not os.path.exists(vis_proc_path) and os.path.exists(vis_xml_path):
            self.warnings.append("Используется текстовый .visual вместо бинарного .visual_processed.")
            self.recommendations.append("Упакуйте .visual в бинарный PackedSection (.visual_processed) для ускорения загрузки.")

        # 3. Глубокий аудит .primitives_processed
        if os.path.exists(prim_proc_path):
            self._audit_primitives(prim_proc_path)

        # 4. Проверка .model
        if os.path.exists(model_path):
            self._audit_model_xml(model_path)
        else:
            self.errors.append("Отсутствует корневой файл .model!")

        return {
            "errors": self.errors,
            "warnings": self.warnings,
            "recommendations": self.recommendations
        }

    def _audit_primitives(self, filepath):
        with open(filepath, "rb") as f:
            magic, = struct.unpack("<I", f.read(4))
            if magic != MAGIC_BIN:
                self.errors.append("Неверный заголовок BinSection в " + filepath)
                return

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
                pos += (name_len + 3) & ~3
                sections[name] = (offset, blob_len)
                offset += (blob_len + 3) & ~3

            for sec_name, (sec_off, sec_len) in sections.iteritems():
                if "vertices" in sec_name:
                    f.seek(sec_off)
                    hdr = f.read(68)
                    v_fmt = hdr[:64].split("\x00", 1)[0]
                    v_cnt, = struct.unpack("<I", hdr[64:68])

                    if not v_fmt.startswith("set3/"):
                        self.warnings.append("Секция '{0}' использует несжатый формат '{1}'.".format(sec_name, v_fmt))
                        self.recommendations.append("Перекодируйте вершины в 'set3/xyznuvtb' (24 байта) для снижения нагрузки на GPU.")

                    if v_cnt > 65535:
                        self.warnings.append("В секции '{0}' {1} вершин (> 65535). Используются тяжелые 32-битные индексы.".format(sec_name, v_cnt))
                        self.recommendations.append("Упростите сетку до <= 65535 вершин для перехода на 16-битные индексы.")

                elif "indices" in sec_name:
                    f.seek(sec_off)
                    hdr = f.read(72)
                    idx_fmt = hdr[:64].split("\x00", 1)[0]
                    idx_cnt, grp_cnt = struct.unpack("<2I", hdr[64:72])

                    if "list32" in idx_fmt:
                        self.warnings.append("Используется 32-битный буфер индексов (list32) в '{0}'.".format(sec_name))
                    if grp_cnt > 3:
                        self.warnings.append("Слишком много групп примитивов ({0} Draw Calls) в '{1}'.".format(grp_cnt, sec_name))
                        self.recommendations.append("Объедините материалы в атлас, чтобы сократить число PrimitiveGroup до 1-2.")

    def _audit_model_xml(self, filepath):
        with open(filepath, "r") as f:
            content = f.read()
        if "<parent>" not in content:
            self.warnings.append("У модели не настроена цепочка LOD (<parent> отсутствует).")
            self.recommendations.append("Создайте lod1/lod2 с редукцией полигонов на 50% или ограничьте <extent> до 60-100 м.")
        if "<extent>" not in content:
            self.warnings.append("Не задана дистанция отсечения <extent>.")
            self.recommendations.append("Добавьте <extent> (например 80.0 для пропсов), чтобы модель не рисовалась на другом конце карты.")

def audit_dds_file(dds_path, max_recommended_size=512):
    """Быстрая проверка заголовка DDS без загрузки всей текстуры"""
    issues = []
    if not os.path.exists(dds_path):
        return ["Файл не найден: " + dds_path]

    with open(dds_path, "rb") as f:
        hdr = f.read(128)
        if len(hdr) < 128 or hdr[:4] != "DDS ":
            return ["Некорректный заголовок DDS: " + dds_path]

        height, width, _, _, mip_count = struct.unpack_from("<5I", hdr, 12)
        four_cc = hdr[84:88]

        if mip_count <= 1:
            issues.append("КРИТИЧНО: Отсутствуют Mipmaps в {0}! Вызовет фризы стриминга и рябь.".format(os.path.basename(dds_path)))
        if width > max_recommended_size or height > max_recommended_size:
            issues.append("Высокое разрешение {0}x{1} в {2}. Для слабых ПК рекомендуется сжать до {3}x{3}.".format(
                width, height, os.path.basename(dds_path), max_recommended_size))
        if four_cc not in ("DXT1", "DXT5", "ATI2", "DX10"):
            issues.append("Неоптимальный формат сжатия '{0}' в {1}. Используйте BC1 (DXT1) или BC3/BC5.".format(
                four_cc, os.path.basename(dds_path)))
    return issues
