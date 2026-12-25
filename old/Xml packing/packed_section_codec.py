import struct
import base64
import xml.etree.ElementTree as ET
from typing import List, Tuple, Dict

MAGIC = b'\x62\xa1\x4e\x45'
VERSION = 0

TYPE_SECTION = 0x0
TYPE_STRING  = 0x1
TYPE_INT     = 0x2
TYPE_FLOAT   = 0x3
TYPE_BOOL    = 0x4
TYPE_BLOB    = 0x5


class PackedSectionCodec:
    def __init__(self):
        self.strings: List[str] = []
        self.string_map: Dict[str, int] = {}

    def _get_string_idx(self, s: str) -> int:
        if s not in self.string_map:
            self.string_map[s] = len(self.strings)
            self.strings.append(s)
        return self.string_map[s]

    # --- DECODER ---
    def decode(self, data: bytes) -> ET.Element:
        if len(data) < 6 or data[:4] != MAGIC:
            raise ValueError("Неверная сигнатура файла (ожидалось 0x62A14E45)")
        if data[4] != VERSION:
            raise ValueError(f"Неподдерживаемая версия формата: {data[4]}")

        offset = 5
        self.strings = []
        # Чтение таблицы строк до пустой строки (\x00)
        while offset < len(data):
            end = data.find(b'\x00', offset)
            if end == -1:
                raise ValueError("Повреждена таблица строк: отсутствует терминирующий ноль")
            if end == offset:  # Пустая строка означает конец таблицы
                offset += 1
                break
            self.strings.append(data[offset:end].decode('utf-8'))
            offset = end + 1

        root = ET.Element("root")
        self._read_section(data, offset, root)
        return root

    def _read_section(self, data: bytes, offset: int, element: ET.Element) -> int:
        num_children, self_desc = struct.unpack_from('<HI', data, offset)
        offset += 6

        self_end = self_desc & 0x0FFFFFFF
        self_type = self_desc >> 28

        children_meta = []
        for _ in range(num_children):
            c_desc, name_idx = struct.unpack_from('<IH', data, offset)
            offset += 6
            if name_idx >= len(self.strings):
                raise IndexError(f"Индекс строки {name_idx} выходит за пределы таблицы")
            children_meta.append((c_desc & 0x0FFFFFFF, c_desc >> 28, self.strings[name_idx]))

        payload_start = offset
        # Чтение собственного значения узла
        if self_end > 0:
            raw_val = data[payload_start : payload_start + self_end]
            element.text = self._decode_value(self_type, raw_val)

        prev_end = self_end
        for c_end, c_type, c_name in children_meta:
            child_el = ET.SubElement(element, c_name)
            chunk = data[payload_start + prev_end : payload_start + c_end]
            if c_type == TYPE_SECTION:
                self._read_section(chunk, 0, child_el)
            else:
                child_el.text = self._decode_value(c_type, chunk)
            prev_end = c_end

        return payload_start + prev_end

    def _decode_value(self, dtype: int, raw: bytes) -> str:
        if dtype == TYPE_STRING:
            return raw.decode('utf-8')
        elif dtype == TYPE_INT:
            if len(raw) == 0:
                return "0"
            elif len(raw) == 4:
                return str(struct.unpack('<i', raw)[0])
            elif len(raw) == 8:
                return str(struct.unpack('<q', raw)[0])
            raise ValueError(f"Некорректная длина INT: {len(raw)}")
        elif dtype == TYPE_FLOAT:
            count = len(raw) // 4
            floats = struct.unpack(f'<{count}f', raw)
            return " ".join(f"{f:.6g}" for f in floats)
        elif dtype == TYPE_BOOL:
            return "true" if (len(raw) > 0 and raw[0] != 0) else "false"
        elif dtype == TYPE_BLOB:
            return base64.b64encode(raw).decode('ascii')
        return ""

    # --- ENCODER ---
    def encode(self, root: ET.Element) -> bytes:
        self.strings = []
        self.string_map = {}

        # Сначала собираем тело корневой секции (чтобы заполнить таблицу строк)
        body = self._write_section(root)

        # Собираем заголовок и таблицу строк
        out = bytearray(MAGIC)
        out.append(VERSION)
        for s in self.strings:
            out.extend(s.encode('utf-8') + b'\x00')
        out.append(0x00)  # Конец таблицы строк
        out.extend(body)
        return bytes(out)

    def _write_section(self, element: ET.Element) -> bytes:
        children = list(element)
        text = (element.text or "").strip()

        self_type, self_raw = self._encode_value(text) if text else (TYPE_SECTION, b'')
        payload = bytearray(self_raw)
        current_offset = len(payload)

        self_desc = (self_type << 28) | current_offset
        children_headers = bytearray()

        for child in children:
            name_idx = self._get_string_idx(child.tag)
            if len(child) > 0:
                c_type = TYPE_SECTION
                c_raw = self._write_section(child)
            else:
                c_text = (child.text or "").strip()
                c_type, c_raw = self._encode_value(c_text)

            payload.extend(c_raw)
            current_offset += len(c_raw)
            c_desc = (c_type << 28) | current_offset
            children_headers.extend(struct.pack('<IH', c_desc, name_idx))

        header = struct.pack('<HI', len(children), self_desc)
        return header + bytes(children_headers) + bytes(payload)

    def _encode_value(self, text: str) -> Tuple[int, bytes]:
        if not text:
            return TYPE_STRING, b''
        low = text.lower()
        if low in ('true', 'false'):
            return TYPE_BOOL, (b'\x01' if low == 'true' else b'')
        try:
            val = int(text)
            if val == 0:
                return TYPE_INT, b''
            if -2147483648 <= val <= 2147483647:
                return TYPE_INT, struct.pack('<i', val)
            return TYPE_INT, struct.pack('<q', val)
        except ValueError:
            pass

        # Проверка на float или вектор из float (Vector2/3/4, Matrix)
        parts = text.split()
        if len(parts) in (1, 2, 3, 4, 12, 16):
            try:
                floats = [float(p) for p in parts]
                return TYPE_FLOAT, struct.pack(f'<{len(floats)}f', *floats)
            except ValueError:
                pass

        return TYPE_STRING, text.encode('utf-8')


# --- ПРОВЕРКА ЦЕЛОСТНОСТИ (SELF-TEST) ---
def verify_roundtrip(binary_data: bytes) -> bool:
    codec = PackedSectionCodec()
    
    # 1. Декодируем исходный бинарник в XML
    xml_tree_1 = codec.decode(binary_data)
    xml_str_1 = ET.tostring(xml_tree_1, encoding='unicode')

    # 2. Кодируем XML обратно в бинарный вид
    repacked_data = codec.encode(xml_tree_1)

    # 3. Повторно декодируем перепакованный файл для структурной сверки
    xml_tree_2 = codec.decode(repacked_data)
    xml_str_2 = ET.tostring(xml_tree_2, encoding='unicode')

    assert xml_str_1 == xml_str_2, "Ошибка целостности: деревья XML не совпадают!"
    print(f"Проверка пройдена! Исходный размер: {len(binary_data)} Б, Перепакованный: {len(repacked_data)} Б")
    return True
