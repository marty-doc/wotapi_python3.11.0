# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/common/holiday_ops_common/configs/piggy_bank_config.py
from __future__ import absolute_import
from future.utils import lmap
from typing import Dict, List, Optional, Callable
from holiday_ops_common.settings import PiggyBankConsts

class PiggyBankConfig(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config
        return

    def getItems(self):
        return lmap(PiggyBankItem, self._config)

    def getItemByIndex(self, idx):
        if 0 <= idx < len(self._config):
            return PiggyBankItem(self._config[idx])
        else:
            return


class PiggyBankItem(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config
        return

    def getID(self):
        return self._config.get(PiggyBankConsts.ID, None)

    def getDependencies(self):
        return self._config.get(PiggyBankConsts.DEPENDENCIES, None)

    def getRewards(self):
        return self._config.get(PiggyBankConsts.REWARDS, None)

    def isActiveItem(self, dependenciesChecker=None):
        dependencies = self.getDependencies()
        if dependenciesChecker is None or dependencies is None:
            return True
        return dependenciesChecker(dependencies)
