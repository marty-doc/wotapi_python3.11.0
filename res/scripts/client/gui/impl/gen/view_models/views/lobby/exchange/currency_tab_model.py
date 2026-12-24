# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/exchange/currency_tab_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.exchange.currency_model import CurrencyModel

class CurrencyTabModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(CurrencyTabModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrencies(self):
        return self._getArray(0)

    def setCurrencies(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getCurrenciesType():
        return CurrencyModel

    def getIsWalletAvailable(self):
        return self._getBool(1)

    def setIsWalletAvailable(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(CurrencyTabModel, self)._initialize()
        self._addArrayProperty('currencies', Array())
        self._addBoolProperty('isWalletAvailable', True)
        return
