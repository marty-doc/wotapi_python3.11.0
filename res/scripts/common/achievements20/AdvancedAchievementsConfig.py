# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/achievements20/AdvancedAchievementsConfig.py
from __future__ import absolute_import
from typing import TYPE_CHECKING
from achievements20.settings import AdvancedAchievementsConst
if TYPE_CHECKING:
    from typing import Optional

class AdvancedAchievementsConfig(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config
        return

    def isAdvancedAchievementEnabled(self):
        return self._config[AdvancedAchievementsConst.ENABLED]

    def isVehicleAchievementsEnabled(self):
        return self.isAdvancedAchievementEnabled() and self._config[AdvancedAchievementsConst.VEHICLE_ACHIEVEMENTS_ENABLED]

    def isCustomizationAchievementsEnabled(self):
        return self.isAdvancedAchievementEnabled() and self._config[AdvancedAchievementsConst.CUSTOMIZATION_ACHIEVEMENTS_ENABLED]

    def getExcludedVehicles(self):
        return self._config[AdvancedAchievementsConst.EXCLUDED_VEHICLES]

    def getExcludedCustomizations(self):
        return self._config[AdvancedAchievementsConst.EXCLUDED_CUSTOMIZATIONS]
