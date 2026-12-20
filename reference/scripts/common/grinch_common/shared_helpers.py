# Embedded file name: grinch/scripts/common/grinch_common/shared_helpers.py
from __future__ import absolute_import
import typing
import weakref
if typing.TYPE_CHECKING:
    from typing import List, Tuple

def safeWeakProxy(entity):
    if type(entity).__name__ == 'weakproxy':
        return entity
    return weakref.proxy(entity)


def splitVehiclePresentPoints(presents):
    return ((presents or []).count(False), (presents or []).count(True))