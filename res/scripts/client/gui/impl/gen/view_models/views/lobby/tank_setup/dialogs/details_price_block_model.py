# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/details_price_block_model.py
from frameworks.wulf import ViewModel

class DetailsPriceBlockModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(DetailsPriceBlockModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrencyName(self):
        return self._getString(0)

    def setCurrencyName(self, value):
        self._setString(0, value)
        return

    def getCountDevice(self):
        return self._getNumber(1)

    def setCountDevice(self, value):
        self._setNumber(1, value)
        return

    def getPriceDevice(self):
        return self._getNumber(2)

    def setPriceDevice(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(DetailsPriceBlockModel, self)._initialize()
        self._addStringProperty('currencyName', '')
        self._addNumberProperty('countDevice', 0)
        self._addNumberProperty('priceDevice', 0)
        return
