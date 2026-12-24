# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py
from frameworks.wulf import ViewModel

class BonusValueModel(ViewModel):
    __slots__ = ()
    MUL_VALUE = 'mul'

    def __init__(self, properties=4, commands=0):
        super(BonusValueModel, self).__init__(properties=properties, commands=commands)
        return

    def getValueKey(self):
        return self._getString(0)

    def setValueKey(self, value):
        self._setString(0, value)
        return

    def getValue(self):
        return self._getReal(1)

    def setValue(self, value):
        self._setReal(1, value)
        return

    def getValueType(self):
        return self._getString(2)

    def setValueType(self, value):
        self._setString(2, value)
        return

    def getIsDebuff(self):
        return self._getBool(3)

    def setIsDebuff(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(BonusValueModel, self)._initialize()
        self._addStringProperty('valueKey', '')
        self._addRealProperty('value', 0.0)
        self._addStringProperty('valueType', 'mul')
        self._addBoolProperty('isDebuff', False)
        return
