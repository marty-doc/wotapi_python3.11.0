# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/rewards_selection_view/reward_option_model.py
from frameworks.wulf import ViewModel

class RewardOptionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(RewardOptionModel, self).__init__(properties=properties, commands=commands)
        return

    def getIconName(self):
        return self._getString(0)

    def setIconName(self, value):
        self._setString(0, value)
        return

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getGiftId(self):
        return self._getNumber(2)

    def setGiftId(self, value):
        self._setNumber(2, value)
        return

    def getTooltipId(self):
        return self._getString(3)

    def setTooltipId(self, value):
        self._setString(3, value)
        return

    def getCount(self):
        return self._getNumber(4)

    def setCount(self, value):
        self._setNumber(4, value)
        return

    def getDescription(self):
        return self._getString(5)

    def setDescription(self, value):
        self._setString(5, value)
        return

    def _initialize(self):
        super(RewardOptionModel, self)._initialize()
        self._addStringProperty('iconName', '')
        self._addStringProperty('name', '')
        self._addNumberProperty('giftId', 0)
        self._addStringProperty('tooltipId', '')
        self._addNumberProperty('count', 0)
        self._addStringProperty('description', '')
        return
