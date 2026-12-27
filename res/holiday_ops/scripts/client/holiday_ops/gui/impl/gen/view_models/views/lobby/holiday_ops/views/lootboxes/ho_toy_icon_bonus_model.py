# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class HoToyIconBonusModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(HoToyIconBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getBigIcon(self):
        return self._getString(9)

    def setBigIcon(self, value):
        self._setString(9, value)
        return

    def getToyID(self):
        return self._getNumber(10)

    def setToyID(self, value):
        self._setNumber(10, value)
        return

    def getIsNew(self):
        return self._getBool(11)

    def setIsNew(self, value):
        self._setBool(11, value)
        return

    def _initialize(self):
        super(HoToyIconBonusModel, self)._initialize()
        self._addStringProperty('bigIcon', '')
        self._addNumberProperty('toyID', 0)
        self._addBoolProperty('isNew', False)
        return
