# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/py2to3/moves/socketserver.py
from __future__ import absolute_import
try:
    from SocketServer import *
except ImportError:
    from socketserver import *
