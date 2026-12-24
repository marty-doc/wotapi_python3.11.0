# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/common/holiday_ops_common/optional_bonuses.py
from __future__ import absolute_import
from future.utils import viewitems, viewvalues
from holiday_ops_common.ho_constants import CurrentHOConstants

def mergeToys(total, key, value, isLeaf=False, count=1, *args):
    result = total.setdefault(key, {})
    for slotID, toysData in viewitems(value):
        slotData = result.setdefault(slotID, {})
        for toyID, toyCount in viewitems(toysData):
            slotData[toyID] = slotData.get(toyID, 0) + count * toyCount

    return


def updateToyBonusCache(bonusNode, cache):
    for slotInfo in viewvalues(bonusNode[CurrentHOConstants.TOYS]):
        for toyID in slotInfo:
            cache.onItemAccepted(CurrentHOConstants.TOYS, toyID)

    return


def updateBonusesInSameGroup(bonusNode, cache):
    for slotInfo in viewvalues(bonusNode[CurrentHOConstants.TOYS]):
        for toyID in slotInfo:
            cache.add(toyID)

    return


def isToyBonusExists(bonusNode, cache):
    for slotInfo in viewvalues(bonusNode[CurrentHOConstants.TOYS]):
        for toyID in slotInfo:
            if cache.isItemExists(CurrentHOConstants.TOYS, toyID):
                return True

    return False


def isToyBonusesInSameGroupAlreadyPicked(bonusNode, cache):
    for slotInfo in viewvalues(bonusNode[CurrentHOConstants.TOYS]):
        for toyID in slotInfo:
            if toyID in cache:
                return True

    return False
