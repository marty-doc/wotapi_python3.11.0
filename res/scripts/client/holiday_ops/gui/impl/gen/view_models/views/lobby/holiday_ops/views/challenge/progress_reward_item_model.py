# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.bonuses.discount_bonus_model import DiscountBonusModel

class ProgressRewardItemModel(DiscountBonusModel):
    __slots__ = ()

    def __init__(self, properties=16, commands=0):
        super(ProgressRewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getIntCD(self):
        return self._getNumber(12)

    def setIntCD(self, value):
        self._setNumber(12, value)
        return

    def getIcon(self):
        return self._getString(13)

    def setIcon(self, value):
        self._setString(13, value)
        return

    def getIconName(self):
        return self._getString(14)

    def setIconName(self, value):
        self._setString(14, value)
        return

    def getRarity(self):
        return self._getString(15)

    def setRarity(self, value):
        self._setString(15, value)
        return

    def _initialize(self):
        super(ProgressRewardItemModel, self)._initialize()
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('icon', '')
        self._addStringProperty('iconName', '')
        self._addStringProperty('rarity', '')
        return
