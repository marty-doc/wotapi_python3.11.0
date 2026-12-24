# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/varint.py
from __future__ import absolute_import
from py2to3.moves.io import FastBytesIO
from struct_helpers import unpackByte, packByte

def encode_zigzag64(n):
    return n << 1 ^ n >> 63


def decode_zigzag(n):
    return n >> 1 ^ -(n & 1)


def encode(number):
    buf = FastBytesIO()
    while True:
        towrite = number & 127
        number >>= 7
        if number:
            buf.write(packByte(towrite | 128))
        else:
            buf.write(packByte(towrite))
            break

    return buf.getvalue()


def decode_stream(stream):
    shift = 0
    result = 0
    while True:
        i = _read_one(stream)
        result |= (i & 127) << shift
        shift += 7
        if not i & 128:
            return result

    return


def decode_bytes(buf):
    return decode_stream(FastBytesIO(buf))


def _read_one(stream):
    c = stream.read(1)
    if c == '':
        raise EOFError('Unexpected EOF while reading bytes')
    return unpackByte(c)
