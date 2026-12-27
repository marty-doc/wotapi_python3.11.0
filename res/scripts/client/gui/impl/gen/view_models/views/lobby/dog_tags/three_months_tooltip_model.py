# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen import R

class ThreeMonthsTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(ThreeMonthsTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getHighlightedIndex(self):
        return self._getNumber(0)

    def setHighlightedIndex(self, value):
        self._setNumber(0, value)
        return

    def getMonthlyValues(self):
        return self._getArray(1)

    def setMonthlyValues(self, value):
        self._setArray(1, value)
        return

    def getMonthNames(self):
        return self._getArray(2)

    def setMonthNames(self, value):
        self._setArray(2, value)
        return

    def getCurrentMonth(self):
        return self._getResource(3)

    def setCurrentMonth(self, value):
        self._setResource(3, value)
        return

    def getProgressNumberType(self):
        return self._getString(4)

    def setProgressNumberType(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(ThreeMonthsTooltipModel, self)._initialize()
        self._addNumberProperty('highlightedIndex', 0)
        self._addArrayProperty('monthlyValues', Array())
        self._addArrayProperty('monthNames', Array())
        self._addResourceProperty('currentMonth', R.invalid())
        self._addStringProperty('progressNumberType', '')
        return
