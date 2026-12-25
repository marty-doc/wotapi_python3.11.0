# -*- coding: utf-8 -*-
import struct

MAGIC_PACKED = 0x62a14e45

TYPE_SECTION = 0
TYPE_STRING  = 1
TYPE_INT     = 2
TYPE_FLOAT   = 3
TYPE_BOOL    = 4
TYPE_BLOB    = 5

class PackedNode(object):
    def __init__(self, name, value="", data_type=TYPE_SECTION):
        self.name = name
        self.value = value
        self.data_type = data_type
        self.children = []

    def add_child(self, name, value="", data_type=TYPE_SECTION):
        node = PackedNode(name, value, data_type)
        self.children.append(node)
        return node

def decode_packed_section(filepath):
    """Декодер бинарного PackedSection (0x62a14e45) в дерево PackedNode"""
    with open(filepath, 'rb') as f:
        data = f.read()

    magic, version = struct.unpack_from('<IB', data, 0)
    if magic != MAGIC_PACKED:
        raise ValueError("Неверный Magic Number для PackedSection")

    pos = 5
    strings = []
    while pos < len(data):
        end_str = data.find('\x00', pos)
        if end_str == pos:
            pos += 1
            break
        strings.append(data[pos:end_str].decode('ascii'))
        pos = end_str + 1

    def read_node(node_name, offset, length, dtype):
        node = PackedNode(node_name, data_type=dtype)
        blob = data[offset : offset + length]

        if dtype == TYPE_SECTION:
            if length < 2:
                return node
            count, = struct.unpack_from('<H', blob, 0)
            desc_offset = 2
            data_start = 2 + count * 6
            prev_end = 0

            for i in xrange(count):
                name_idx, end_and_type = struct.unpack_from('<HI', blob, desc_offset + i * 6)
                c_end = end_and_type & 0x0FFFFFFF
                c_type = (end_and_type >> 28) & 0xF
                c_len = c_end - prev_end
                child = read_node(strings[name_idx], offset + data_start + prev_end, c_len, c_type)
                node.children.append(child)
                prev_end = c_end

        elif dtype == TYPE_STRING:
            node.value = blob.decode('utf-8', 'ignore')

        elif dtype == TYPE_INT:
            if length == 0:
                node.value = 0
            elif length == 1:
                node.value = struct.unpack('<b', blob)[0]
            elif length == 2:
                node.value = struct.unpack('<h', blob)[0]
            elif length == 4:
                node.value = struct.unpack('<i', blob)[0]
            elif length == 8:
                node.value = struct.unpack('<q', blob)[0]

        elif dtype == TYPE_FLOAT:
            f_count = length // 4
            vals = struct.unpack('<{0}f'.format(f_count), blob)
            node.value = vals[0] if f_count == 1 else vals

        elif dtype == TYPE_BOOL:
            node.value = (length == 1 and blob == '\x01')

        return node

    return read_node("root", pos, len(data) - pos, TYPE_SECTION)

def _pack_leaf_value(node):
    dtype = node.data_type
    val = node.value

    if dtype == TYPE_BOOL:
        return '\x01' if bool(val) else ''

    elif dtype == TYPE_INT:
        ival = int(val)
        if ival == 0:
            return ''
        elif -128 <= ival <= 127:
            return struct.pack('<b', ival)
        elif -32768 <= ival <= 32767:
            return struct.pack('<h', ival)
        elif -2147483648 <= ival <= 2147483647:
            return struct.pack('<i', ival)
        else:
            return struct.pack('<q', ival)

    elif dtype == TYPE_FLOAT:
        if isinstance(val, (tuple, list)):
            return struct.pack('<{0}f'.format(len(val)), *[float(x) for x in val])
        return struct.pack('<f', float(val))

    elif dtype == TYPE_STRING:
        clean_str = str(val).strip()
        return clean_str.encode('utf-8')

    return ''

def encode_packed_section(filepath, root_node):
    """Кодировщик дерева PackedNode в минимальный бинарный файл PackedSection"""
    unique_tags = set()

    def collect_tags(n):
        for c in n.children:
            unique_tags.add(c.name.strip())
            collect_tags(c)

    collect_tags(root_node)
    sorted_tags = sorted(unique_tags)
    tag_to_idx = {tag: i for i, tag in enumerate(sorted_tags)}

    def serialize(n):
        if n.data_type != TYPE_SECTION:
            return _pack_leaf_value(n)

        count = len(n.children)
        if count == 0:
            return struct.pack('<H', 0)

        descriptors = bytearray()
        blobs = []
        offset = 0

        for child in n.children:
            b = serialize(child)
            blobs.append(b)
            offset += len(b)
            if offset > 0x0FFFFFFF:
                raise OverflowError("Превышен лимит 256 МБ внутри секции: " + child.name)

            idx = tag_to_idx[child.name.strip()]
            packed_meta = (offset & 0x0FFFFFFF) | ((child.data_type & 0xF) << 28)
            descriptors.extend(struct.pack('<HI', idx, packed_meta))

        out = bytearray(struct.pack('<H', count))
        out.extend(descriptors)
        for b in blobs:
            out.extend(b)
        return bytes(out)

    with open(filepath, 'wb') as f:
        f.write(struct.pack('<IB', MAGIC_PACKED, 0))
        for tag in sorted_tags:
            f.write(tag.encode('ascii') + '\x00')
        f.write('\x00')
        f.write(serialize(root_node))
