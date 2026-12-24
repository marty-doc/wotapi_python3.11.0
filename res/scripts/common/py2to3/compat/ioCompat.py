# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/py2to3/compat/ioCompat.py
from __future__ import absolute_import
import typing
from past.builtins import unicode

def _toUnicode(value, errors='replace'):
    if isinstance(value, unicode):
        return value
    if isinstance(value, bytes):
        return value.decode('utf-8', errors=errors)
    return unicode(value)


class UnicodeFileAdapter(object):

    def __init__(self, target):
        self.target = target
        return

    def write(self, data):
        return self.target.write(_toUnicode(data))

    def writelines(self, lines):
        return self.target.writelines(_toUnicode(line) for line in lines)

    def __getattr__(self, name):
        return getattr(self.target, name)
