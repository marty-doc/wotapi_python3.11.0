# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/level_rewards_group_model.py
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class LevelRewardsGroupModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(LevelRewardsGroupModel, self).__init__(properties=properties, commands=commands)
        return

    def getOverlayType(self):
        return self._getString(9)

    def setOverlayType(self, value):
        self._setString(9, value)
        return

    def _initialize(self):
        super(LevelRewardsGroupModel, self)._initialize()
        self._addStringProperty('overlayType', '')
        return
