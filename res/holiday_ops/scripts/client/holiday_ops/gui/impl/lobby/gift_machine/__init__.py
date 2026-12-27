# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gift_machine/__init__.py
from __future__ import absolute_import, division
import math
from helpers import time_utils

def getRentDaysLeftByExpiryTime(rentExpiryTime):
    currentTime = time_utils.getCurrentTimestamp()
    rentLeftTime = rentExpiryTime - currentTime if rentExpiryTime > currentTime else 0
    return int(math.ceil(rentLeftTime / time_utils.ONE_DAY))


def getVehicleRewardSpecialArg(reward, index, default=None):
    specialArgs = reward.get('specialArgs', [])
    argsLen = len(specialArgs)
    value = specialArgs[index] if index < argsLen else None
    if value is None:
        return default
    else:
        return value
