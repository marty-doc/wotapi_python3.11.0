# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/dict2model/models.py
from __future__ import absolute_import
import typing
from itertools import chain

class Model(object):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        super(Model, self).__init__()
        return

    def toDict(self):
        slots = set(chain.from_iterable(getattr(cls, '__slots__', tuple()) for cls in self.__class__.__mro__))
        return {attr: getattr(self, attr) for attr in slots if hasattr(self, attr)}

    def _reprArgs(self):
        return ''

    def __repr__(self):
        return ('<{}({})>').format(self.__class__.__name__, self._reprArgs() or str(self.toDict()))
