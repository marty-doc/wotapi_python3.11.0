# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/pet_system_common/BonusConfig.py
from __future__ import absolute_import
import typing
from pet_system_common.pet_constants import PetBonusesConsts as pc
if typing.TYPE_CHECKING:
    from typing import Dict

class BonusConfig(object):

    def __init__(self, config):
        self._config = config
        return

    def getBonuses(self):
        return self._config

    def getBonusById(self, bonusID):
        return self._config.get(bonusID, {})

    def getBonusResources(self, bonusID):
        return self.getBonusById(bonusID).get(pc.BONUS_RESOURCE, pc.EMPTY_BONUS)
