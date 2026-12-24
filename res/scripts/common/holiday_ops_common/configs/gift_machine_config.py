# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py
from __future__ import absolute_import
from future.utils import viewitems
from typing import Optional, Dict, Callable
from holiday_ops_common.settings import GiftMachineConsts

class GiftMachineConfig(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config
        return

    def getCoinID(self):
        return self._config.get(GiftMachineConsts.GIFT_MACHINE_COIN_ID)

    def getCoinPrice(self):
        return self._config.get(GiftMachineConsts.GIFT_MACHINE_COIN_PRICE, 0)

    def getCoinType(self):
        return self._config.get(GiftMachineConsts.GIFT_MACHINE_COIN_TYPE, '')

    def getDependencies(self):
        return self._config.get(GiftMachineConsts.GIFT_MACHINE_DEPENDENCIES, {})

    def checkDependencies(self, currencyLevel, tokensCountGetter):
        for dependencyName, dependencyValue in viewitems(self.getDependencies()):
            if dependencyName == GiftMachineConsts.LEVEL_DEPENDENCY:
                if currencyLevel < dependencyValue:
                    return False
            elif dependencyName == GiftMachineConsts.TOKENS_DEPENDENCY:
                if any(tokensCountGetter(tokenID) < tokenCount for tokenID, tokenCount in viewitems(dependencyValue)):
                    return False

        return True
