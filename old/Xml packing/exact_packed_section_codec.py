import struct
import json
import base64
from typing import Any, Dict, List

MAGIC = b'\x62\xa1\x4e\x45'
VERSION = 0

TYPE_SECTION = 0x0
TYPE_STRING  = 0x1
TYPE_INT     = 0x2
TYPE_FLOAT   = 0x3
TYPE_BOOL    = 0x4
TYPE_BLOB    = 0x5

TYPE_NAMES = {
    TYPE_SECTION: "section",
    TYPE_STRING:  "string",
    TYPE_INT:     "int",
    TYPE_FLOAT:   "float",
    TYPE_BOOL:    "bool",
    TYPE_BLOB:    "blob",
}
NAME_TO_TYPE = {v: k for k, v in TYPE_NAMES.items()}


class ExactPackedSectionCodec:
    def decode_to_dict(self, data: bytes) -> Dict[str, Any]:
        if len(data) < 6 or data[:4] != MAGIC:
            raise ValueError("Неверная сигнатура файла (ожидалось 0x62A14E45)")
        if data[4] != VERSION:
            raise ValueError(f"Неподдерживаемая версия: {data[4]}")

        offset = 5
        strings: List[str] = []
        while offset < len(data):
            end = data.find(b'\x00', offset)
            if end == -1:
                raise ValueError("Повреждена таблица строк")
            if end == offset:
                offset += 1
                break
            strings.append(data[offset:end].decode('utf-8'))
            offset = end + 1

        root_node = self._read_node(data, offset, strings, name="root")
        return {
            "version": data[4],
            "string_table": strings,
            "root": root_node
        }

    def _read_node(self, data: bytes, offset: int, strings: List[str], name: str) -> Dict[str, Any]:
        num_children, self_desc = struct.unpack_from('<HI', data, offset)
        offset += 6

        self_end = self_desc & 0x0FFFFFFF
        self_type = self_desc >> 28

        children_meta = []
        for _ in range(num_children):
            c_desc, name_idx = struct.unpack_from('<IH', data, offset)
            offset += 6
            children_meta.append((c_desc & 0x0FFFFFFF, c_desc >> 28, strings[name_idx]))

        payload_start = offset
        raw_self = data[payload_start : payload_start + self_end]

        node: Dict[str, Any] = {
            "name": name,
            "type": TYPE_NAMES[self_type],
            "value": self._decode_raw(self_type, raw_self),
            "children": []
        }

        prev_end = self_end
        for c_end, c_type, c_name in children_meta:
            chunk = data[payload_start + prev_end : payload_start + c_end]
            if c_type == TYPE_SECTION:
                child_node = self._read_node(chunk, 0, strings, name=c_name)
            else:
                child_node = {
                    "name": c_name,
                    "type": TYPE_NAMES[c_type],
                    "value": self._decode_raw(c_type, chunk),
                    "children": []
                }
            node["children"].append(child_node)
            prev_end = c_end

        return node

    def _decode_raw(self, dtype: int, raw: bytes) -> Any:
        if dtype == TYPE_SECTION:
            return None
        elif dtype == TYPE_STRING:
            return raw.decode('utf-8')
        elif dtype == TYPE_INT:
            if len(raw) == 0:
                return {"val": 0, "size": 0}
            elif len(raw) == 4:
                return {"val": struct.unpack('<i', raw)[0], "size": 4}
            elif len(raw) == 8:
                return {"val": struct.unpack('<q', raw)[0], "size": 8}
            raise ValueError(f"Неизвестный размер INT: {len(raw)}")
        elif dtype == TYPE_FLOAT:
            count = len(raw) // 4
            return list(struct.unpack(f'<{count}f', raw))
        elif dtype == TYPE_BOOL:
            return len(raw) > 0 and raw[0] != 0
        elif dtype == TYPE_BLOB:
            return base64.b64encode(raw).decode('ascii')
        raise ValueError(f"Неизвестный тип данных: {dtype}")

    def encode_from_dict(self, doc: Dict[str, Any]) -> bytes:
        strings: List[str] = list(doc.get("string_table", []))
        string_map: Dict[str, int] = {s: i for i, s in enumerate(strings)}

        body = self._write_node(doc["root"], strings, string_map)

        out = bytearray(MAGIC)
        out.append(doc.get("version", VERSION))
        for s in strings:
            out.extend(s.encode('utf-8') + b'\x00')
        out.append(0x00)
        out.extend(body)
        return bytes(out)

    def _write_node(self, node: Dict[str, Any], strings: List[str], string_map: Dict[str, int]) -> bytes:
        children = node.get("children", [])
        self_type = NAME_TO_TYPE[node["type"]]
        self_raw = self._encode_raw(self_type, node["value"])

        payload = bytearray(self_raw)
        current_offset = len(payload)
        self_desc = (self_type << 28) | current_offset
        children_headers = bytearray()

        for child in children:
            c_name = child["name"]
            if c_name not in string_map:
                string_map[c_name] = len(strings)
                strings.append(c_name)
            name_idx = string_map[c_name]

            c_type = NAME_TO_TYPE[child["type"]]
            if c_type == TYPE_SECTION:
                c_raw = self._write_node(child, strings, string_map)
            else:
                c_raw = self._encode_raw(c_type, child["value"])

            payload.extend(c_raw)
            current_offset += len(c_raw)
            c_desc = (c_type << 28) | current_offset
            children_headers.extend(struct.pack('<IH', c_desc, name_idx))

        header = struct.pack('<HI', len(children), self_desc)
        return header + bytes(children_headers) + bytes(payload)

    def _encode_raw(self, dtype: int, val: Any) -> bytes:
        if dtype == TYPE_SECTION:
            return b''
        elif dtype == TYPE_STRING:
            return val.encode('utf-8')
        elif dtype == TYPE_INT:
            if isinstance(val, dict):
                num, size = val["val"], val["size"]
                if size == 0:
                    return b''
                elif size == 4:
                    return struct.pack('<i', num)
                elif size == 8:
                    return struct.pack('<q', num)
            if val == 0:
                return b''
            if -2147483648 <= val <= 2147483647:
                return struct.pack('<i', val)
            return struct.pack('<q', val)
        elif dtype == TYPE_FLOAT:
            return struct.pack(f'<{len(val)}f', *val)
        elif dtype == TYPE_BOOL:
            return b'\x01' if val else b''
        elif dtype == TYPE_BLOB:
            return base64.b64decode(val)
        raise ValueError(f"Неизвестный тип данных: {dtype}")


def verify_bit_exact(original_bytes: bytes) -> bool:
    codec = ExactPackedSectionCodec()

    decoded_dict = codec.decode_to_dict(original_bytes)
    json_str = json.dumps(decoded_dict, ensure_ascii=False, indent=2)

    restored_dict = json.loads(json_str)
    repacked_bytes = codec.encode_from_dict(restored_dict)

    if original_bytes != repacked_bytes:
        for i, (b1, b2) in enumerate(zip(original_bytes, repacked_bytes)):
            if b1 != b2:
                raise AssertionError(f"Расхождение в байте {i}: было 0x{b1:02X}, стало 0x{b2:02X}")
        raise AssertionError(f"Разная длина: было {len(original_bytes)}, стало {len(repacked_bytes)}")

    print(f"100% побайтовое совпадение! Размер: {len(original_bytes)} байт.")
    return True
