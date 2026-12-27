# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/py2to3/patched_typing.py
from __future__ import absolute_import
import abc, typing
from future.utils import PY2
if not typing.TYPE_CHECKING and PY2:

    class _RuntimeGenericMeta(abc.ABCMeta):

        def __getitem__(cls, item):
            return cls


    class Generic(object):
        __metaclass__ = _RuntimeGenericMeta
        __slots__ = ()


else:
    Generic = typing.Generic
__all__ = ('Generic', )
