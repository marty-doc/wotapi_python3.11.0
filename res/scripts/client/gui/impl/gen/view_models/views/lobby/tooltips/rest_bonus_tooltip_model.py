# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/rest_bonus_tooltip_model.py
from frameworks.wulf import ViewModel

class RestBonusTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(RestBonusTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getMultiplier(self):
        return self._getNumber(0)

    def setMultiplier(self, value):
        self._setNumber(0, value)
        return

    def getResetTimestamp(self):
        return self._getNumber(1)

    def setResetTimestamp(self, value):
        self._setNumber(1, value)
        return

    def getEndTimestamp(self):
        return self._getNumber(2)

    def setEndTimestamp(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(RestBonusTooltipModel, self)._initialize()
        self._addNumberProperty('multiplier', 0)
        self._addNumberProperty('resetTimestamp', 0)
        self._addNumberProperty('endTimestamp', 0)
        return
