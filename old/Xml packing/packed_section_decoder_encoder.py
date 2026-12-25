# -*- coding: utf-8 -*-
import os
import sys
import struct
import base64
import xml.etree.ElementTree as ET
from xml.dom import minidom

# Константы формата BigWorld PackedSection
PACKED_HEADER = 0x62a14e45
VERSION = 0

# Типы данных в бинарном XML
TYPE_DATA_SECTION = 0x0
TYPE_STRING       = 0x1
TYPE_INT          = 0x2
TYPE_FLOAT        = 0x3
TYPE_BOOL         = 0x4
TYPE_BLOB         = 0x5
TYPE_ENCRYPTED    = 0x6


class PackedSectionError(Exception):
    pass


def is_packed(data):
    """Проверяет, является ли буфер байтов запакованным PackedSection."""
    if len(data) < 5:
        return False
    magic = struct.unpack('<I', data[:4])[0]
    return magic == PACKED_HEADER


def validate_xml_string(xml_str):
    """Проверяет синтаксис XML и возвращает (True, None) или (False, текст_ошибки)."""
    try:
        ET.fromstring(xml_str)
        return True, None
    except ET.ParseError as e:
        return False, u"Ошибка синтаксиса XML (строка {}, колонка {}): {}".format(
            e.position[0], e.position[1], str(e)
        )
    except Exception as e:
        return False, u"Ошибка разбора XML: {}".format(str(e))


def _prettify_xml(elem):
    """Форматирует XML-дерево с красивыми отступами и табуляцией."""
    rough_string = ET.tostring(elem, 'utf-8')
    reparsed = minidom.parseString(rough_string)
    pretty = reparsed.toprettyxml(indent="\t", encoding="utf-8")
    lines = [line for line in pretty.splitlines() if line.strip() and not line.startswith("<?xml")]
    return "\n".join(lines) + "\n"


def _infer_type_and_pack(text_val):
    """Определяет тип значения (bool, int, float, string) и пакует в байты BigWorld."""
    if text_val is None:
        return TYPE_STRING, ""
    
    val = text_val.strip()
    if val == "":
        return TYPE_STRING, ""

    # Проверка на Bool
    low = val.lower()
    if low == "true":
        return TYPE_BOOL, "\x01"
    if low == "false":
        return TYPE_BOOL, "\x00"

    # Проверка на Integer (BigWorld использует 8, 16, 32 или 64 бит в зависимости от размера)
    try:
        if not (len(val) > 1 and val.startswith("0") and not val.startswith("-")):
            ival = int(val)
            if ival == 0:
                return TYPE_INT, ""
            elif -128 <= ival <= 127:
                return TYPE_INT, struct.pack('<b', ival)
            elif -32768 <= ival <= 32767:
                return TYPE_INT, struct.pack('<h', ival)
            elif -2147483648 <= ival <= 2147483647:
                return TYPE_INT, struct.pack('<i', ival)
            else:
                return TYPE_INT, struct.pack('<q', ival)
    except ValueError:
        pass

    # Проверка на Float / Вектор (список float через пробел: Vector2, Vector3, Vector4, Matrix)
    parts = val.split()
    try:
        floats = [float(p) for p in parts]
        if len(floats) in (1, 2, 3, 4, 12, 16) and all('.' in p or 'e' in p.lower() for p in parts):
            packed_floats = struct.pack('<' + 'f' * len(floats), *floats)
            return TYPE_FLOAT, packed_floats
    except ValueError:
        pass

    # По умолчанию — обычная UTF-8 строка
    if isinstance(text_val, unicode):
        return TYPE_STRING, text_val.encode('utf-8')
    return TYPE_STRING, str(text_val)


def _unpack_value(vtype, raw_bytes):
    """Распаковывает бинарное значение обратно в строку для XML."""
    if vtype == TYPE_STRING:
        return raw_bytes.decode('utf-8', errors='replace')
    
    elif vtype == TYPE_INT:
        length = len(raw_bytes)
        if length == 0:
            return "0"
        elif length == 1:
            return str(struct.unpack('<b', raw_bytes)[0])
        elif length == 2:
            return str(struct.unpack('<h', raw_bytes)[0])
        elif length == 4:
            return str(struct.unpack('<i', raw_bytes)[0])
        elif length == 8:
            return str(struct.unpack('<q', raw_bytes)[0])
        return "0"

    elif vtype == TYPE_FLOAT:
        count = len(raw_bytes) // 4
        if count == 0:
            return "0.0"
        floats = struct.unpack('<' + 'f' * count, raw_bytes)
        return " ".join("{:.6g}".format(f) for f in floats)

    elif vtype == TYPE_BOOL:
        if len(raw_bytes) > 0 and raw_bytes[0] != "\x00":
            return "true"
        return "false"

    elif vtype == TYPE_BLOB:
        return base64.b64encode(raw_bytes)

    elif vtype == TYPE_ENCRYPTED:
        raise PackedSectionError(u"Обнаружена зашифрованная секция (TYPE_ENCRYPTED). Требуется ключ расшифровки WG.")

    return ""


def decode_bytes(data, root_name="root"):
    """Декодирует бинарный PackedSection в читаемую XML-строку."""
    if not is_packed(data):
        text = data.decode('utf-8') if isinstance(data, str) else data
        ok, err = validate_xml_string(text)
        if not ok:
            raise PackedSectionError(err)
        return text

    version = ord(data[4])
    if version != 0:
        raise PackedSectionError(u"Неподдерживаемая версия PackedSection: {}".format(version))

    # 1. Читаем таблицу строк (String Table)
    pos = 5
    strings = []
    while pos < len(data):
        end_str = data.find('\x00', pos)
        if end_str == -1:
            raise PackedSectionError(u"Повреждена таблица строк в PackedSection.")
        if end_str == pos:
            pos += 1
            break
        strings.append(data[pos:end_str].decode('utf-8', errors='replace'))
        pos = end_str + 1

    # 2. Рекурсивный разбор узлов (DataSection)
    def parse_node(offset, tag_name):
        if offset + 6 > len(data):
            raise PackedSectionError(u"Неожиданный конец файла при чтении узла.")

        children_count = struct.unpack('<H', data[offset:offset+2])[0]
        self_desc = struct.unpack('<I', data[offset+2:offset+6])[0]
        
        self_end = self_desc & 0x0FFFFFFF
        self_type = (self_desc >> 28) & 0xF

        records_start = offset + 6
        records_end = records_start + children_count * 6
        if records_end > len(data):
            raise PackedSectionError(u"Повреждена таблица дочерних элементов.")

        elem = ET.Element(tag_name)
        
        if self_end > 0:
            val_bytes = data[records_end : records_end + self_end]
            elem.text = _unpack_value(self_type, val_bytes)

        curr_data_pos = records_end + self_end

        for i in range(children_count):
            rec_off = records_start + i * 6
            child_desc, name_idx = struct.unpack('<IH', data[rec_off:rec_off+6])
            
            child_end = child_desc & 0x0FFFFFFF
            child_type = (child_desc >> 28) & 0xF
            
            if name_idx >= len(strings):
                raise PackedSectionError(u"Индекс имени тега вне диапазона словаря.")
            child_name = strings[name_idx]
            
            child_len = child_end - (curr_data_pos - records_end)
            child_slice = data[curr_data_pos : curr_data_pos + child_len]
            curr_data_pos += child_len

            if child_type == TYPE_DATA_SECTION:
                child_elem = parse_node(curr_data_pos - child_len, child_name)
                elem.append(child_elem)
            else:
                child_elem = ET.Element(child_name)
                child_elem.text = _unpack_value(child_type, child_slice)
                elem.append(child_elem)

        return elem

    root_elem = parse_node(pos, root_name)
    return _prettify_xml(root_elem)


def encode_xml(xml_str):
    """Проверяет синтаксис XML и кодирует его в бинарный формат PackedSection."""
    ok, err = validate_xml_string(xml_str)
    if not ok:
        raise PackedSectionError(err)

    root = ET.fromstring(xml_str)
    string_dict = {}
    string_list = []

    def get_str_idx(name):
        if name not in string_dict:
            string_dict[name] = len(string_list)
            string_list.append(name)
        return string_dict[name]

    def serialize_node(elem):
        children = list(elem)
        
        has_own_text = elem.text is not None and elem.text.strip() != ""
        if has_own_text:
            self_type, self_bytes = _infer_type_and_pack(elem.text)
        else:
            self_type, self_bytes = TYPE_DATA_SECTION, ""

        self_len = len(self_bytes)
        self_desc = (self_type << 28) | (self_len & 0x0FFFFFFF)

        records = []
        payloads = [self_bytes]
        current_offset = self_len

        for child in children:
            name_idx = get_str_idx(child.tag)
            if len(child) > 0:
                c_type = TYPE_DATA_SECTION
                c_bytes = serialize_node(child)
            else:
                c_type, c_bytes = _infer_type_and_pack(child.text)

            current_offset += len(c_bytes)
            c_desc = (c_type << 28) | (current_offset & 0x0FFFFFFF)
            records.append(struct.pack('<IH', c_desc, name_idx))
            payloads.append(c_bytes)

        header = struct.pack('<HI', len(children), self_desc)
        return header + "".join(records) + "".join(payloads)

    body_bytes = serialize_node(root)

    out = [struct.pack('<IB', PACKED_HEADER, VERSION)]
    for s in string_list:
        out.append(s.encode('utf-8') + '\x00')
    out.append('\x00')
    out.append(body_bytes)

    return "".join(out)


def process_data(raw_data, force_mode=None):
    """
    Универсальная функция-воркер для интеграции в другие скрипты:
    - force_mode=None: автоопределение (бинарный -> в текст, текст -> в бинарный)
    - force_mode='decode': принудительно в читаемый XML
    - force_mode='encode': принудительно в PackedSection
    """
    packed = is_packed(raw_data)
    if force_mode == 'decode' or (force_mode is None and packed):
        return decode_bytes(raw_data)
    elif force_mode == 'encode' or (force_mode is None and not packed):
        return encode_xml(raw_data)
    else:
        raise PackedSectionError(u"Неизвестный режим работы: {}".format(force_mode))


def process_file(input_path, output_path=None, mode=None):
    """Обрабатывает файл на диске: проверяет, конвертирует и сохраняет результат."""
    if not os.path.isfile(input_path):
        raise PackedSectionError(u"Файл не найден: {}".format(input_path))

    with open(input_path, 'rb') as f:
        raw_data = f.read()

    packed = is_packed(raw_data)
    if mode is None:
        mode = 'decode' if packed else 'encode'

    if mode == 'check':
        if packed:
            decode_bytes(raw_data)
            return u"[OK] Бинарный PackedSection валиден: {}".format(input_path)
        else:
            ok, err = validate_xml_string(raw_data)
            if ok:
                return u"[OK] Текстовый XML валиден: {}".format(input_path)
            else:
                raise PackedSectionError(err)

    result = process_data(raw_data, force_mode=mode)

    if output_path is None:
        base, ext = os.path.splitext(input_path)
        suffix = "_decoded" if mode == 'decode' else "_packed"
        output_path = base + suffix + ext

    write_mode = 'w' if mode == 'decode' else 'wb'
    with open(output_path, write_mode) as f:
        if mode == 'decode' and isinstance(result, unicode):
            f.write(result.encode('utf-8'))
        else:
            f.write(result)

    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Использование (Python 2.7):")
        print("  python packed_section_decoder_encoder.py <входной_файл> [выходной_файл] [--decode|--encode|--check]")
        sys.exit(1)

    in_file = sys.argv[1]
    out_file = None
    run_mode = None

    for arg in sys.argv[2:]:
        if arg == '--decode':
            run_mode = 'decode'
        elif arg == '--encode':
            run_mode = 'encode'
        elif arg == '--check':
            run_mode = 'check'
        else:
            out_file = arg

    try:
        res = process_file(in_file, out_file, mode=run_mode)
        print(u"Успешно: {}".format(res))
    except PackedSectionError as e:
        print(u"ОШИБКА: {}".format(e))
        sys.exit(2)
