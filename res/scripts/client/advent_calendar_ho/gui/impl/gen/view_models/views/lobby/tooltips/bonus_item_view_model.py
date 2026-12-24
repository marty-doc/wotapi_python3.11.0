# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py
from frameworks.wulf import Array, ViewModel

class BonusItemViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BonusItemViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getValue(self):
        return self._getArray(1)

    def setValue(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getValueType():
        return unicode

    def getIconName(self):
        return self._getString(2)

    def setIconName(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(BonusItemViewModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addArrayProperty('value', Array())
        self._addStringProperty('iconName', '')
        return
