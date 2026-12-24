# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/common/grinch_common/shared_helpers.py
from __future__ import absolute_import
import typing, weakref
if typing.TYPE_CHECKING:
    from typing import List, Tuple

def safeWeakProxy(entity):
    if type(entity).__name__ == 'weakproxy':
        return entity
    return weakref.proxy(entity)


def splitVehiclePresentPoints(presents):
    return (
     (presents or []).count(False), (presents or []).count(True))
