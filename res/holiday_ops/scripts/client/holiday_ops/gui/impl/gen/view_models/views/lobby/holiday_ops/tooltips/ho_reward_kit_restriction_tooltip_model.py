# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_reward_kit_restriction_tooltip_model.py
from frameworks.wulf import ViewModel

class HoRewardKitRestrictionTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(HoRewardKitRestrictionTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getMaxCount(self):
        return self._getNumber(0)

    def setMaxCount(self, value):
        self._setNumber(0, value)
        return

    def getCount(self):
        return self._getNumber(1)

    def setCount(self, value):
        self._setNumber(1, value)
        return

    def getIsLastDay(self):
        return self._getBool(2)

    def setIsLastDay(self, value):
        self._setBool(2, value)
        return

    def getCountdownTimestamp(self):
        return self._getNumber(3)

    def setCountdownTimestamp(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(HoRewardKitRestrictionTooltipModel, self)._initialize()
        self._addNumberProperty('maxCount', 0)
        self._addNumberProperty('count', 0)
        self._addBoolProperty('isLastDay', False)
        self._addNumberProperty('countdownTimestamp', 0)
        return
