# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/ctypes/test/test_delattr.py
import unittest
from ctypes import *

class X(Structure):
    _fields_ = [
     (
      'foo', c_int)]


class TestCase(unittest.TestCase):

    def test_simple(self):
        self.assertRaises(TypeError, delattr, c_int(42), 'value')
        return

    def test_chararray(self):
        self.assertRaises(TypeError, delattr, (c_char * 5)(), 'value')
        return

    def test_struct(self):
        self.assertRaises(TypeError, delattr, X(), 'foo')
        return


if __name__ == '__main__':
    unittest.main()
