# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class GuestRewardItemModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=13, commands=0):
        super(GuestRewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getIntCD(self):
        return self._getNumber(9)

    def setIntCD(self, value):
        self._setNumber(9, value)
        return

    def getHasNewActivity(self):
        return self._getBool(10)

    def setHasNewActivity(self, value):
        self._setBool(10, value)
        return

    def getIconSmall(self):
        return self._getString(11)

    def setIconSmall(self, value):
        self._setString(11, value)
        return

    def getIconBig(self):
        return self._getString(12)

    def setIconBig(self, value):
        self._setString(12, value)
        return

    def _initialize(self):
        super(GuestRewardItemModel, self)._initialize()
        self._addNumberProperty('intCD', 0)
        self._addBoolProperty('hasNewActivity', False)
        self._addStringProperty('iconSmall', '')
        self._addStringProperty('iconBig', '')
        return
