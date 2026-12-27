# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/abilities/common.py
from __future__ import absolute_import
from future.utils import viewitems
from vehicle_systems.tankStructure import TankPartNames

def _getVisibleGunLength(appearance):
    maxBounds = appearance.collisions.getBoundingBox(TankPartNames.getIdx(TankPartNames.GUN))[1]
    return maxBounds[2]


def getEffectSuffixForGunLength(rangeMap, appearance):
    length = _getVisibleGunLength(appearance)
    for name, (low, high) in viewitems(rangeMap):
        if low < length <= high:
            return name

    return
