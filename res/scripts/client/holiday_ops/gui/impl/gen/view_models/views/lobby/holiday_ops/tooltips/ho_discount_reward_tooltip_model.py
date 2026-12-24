# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_discount_reward_tooltip_model.py
from frameworks.wulf import ViewModel

class HoDiscountRewardTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(HoDiscountRewardTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getLevel(self):
        return self._getNumber(0)

    def setLevel(self, value):
        self._setNumber(0, value)
        return

    def getSelectedVehicle(self):
        return self._getString(1)

    def setSelectedVehicle(self, value):
        self._setString(1, value)
        return

    def getDiscount(self):
        return self._getNumber(2)

    def setDiscount(self, value):
        self._setNumber(2, value)
        return

    def getIsCurrentProgressionCompleted(self):
        return self._getBool(3)

    def setIsCurrentProgressionCompleted(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(HoDiscountRewardTooltipModel, self)._initialize()
        self._addNumberProperty('level', 0)
        self._addStringProperty('selectedVehicle', '')
        self._addNumberProperty('discount', 0)
        self._addBoolProperty('isCurrentProgressionCompleted', False)
        return
