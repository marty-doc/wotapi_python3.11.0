# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/py2to3/moves/collections/__init__.py
from __future__ import absolute_import
from py2to3.utils import PY3
if PY3:
    from collections import *
else:
    from collections import *
    from UserList import UserList
    from UserDict import UserDict
    from UserString import UserString
    from future.backports.misc import ChainMap, count, recursive_repr
