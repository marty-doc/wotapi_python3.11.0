# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/exchange/currency_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class CurrencyType(Enum):
    CREDITS = 'credits'
    GOLD = 'gold'
    CRYSTAL = 'crystal'
    FREEXP = 'freeXP'


class CurrencyModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(CurrencyModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrencyType(self):
        return CurrencyType(self._getString(0))

    def setCurrencyType(self, value):
        self._setString(0, value.value)
        return

    def getValue(self):
        return self._getNumber(1)

    def setValue(self, value):
        self._setNumber(1, value)
        return

    def getTooltipId(self):
        return self._getNumber(2)

    def setTooltipId(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(CurrencyModel, self)._initialize()
        self._addStringProperty('currencyType', CurrencyType.GOLD.value)
        self._addNumberProperty('value', 0)
        self._addNumberProperty('tooltipId', 0)
        return
