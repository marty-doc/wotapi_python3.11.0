# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/page/header/wallet_model.py
from frameworks.wulf import Map, ViewModel
from gui.impl.gen.view_models.views.lobby.page.header.currency_model import CurrencyModel

class WalletModel(ViewModel):
    __slots__ = ('onCurrencyAction', )

    def __init__(self, properties=1, commands=1):
        super(WalletModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrencies(self):
        return self._getMap(0)

    def setCurrencies(self, value):
        self._setMap(0, value)
        return

    @staticmethod
    def getCurrenciesType():
        return (unicode, CurrencyModel)

    def _initialize(self):
        super(WalletModel, self)._initialize()
        self._addMapProperty('currencies', Map(unicode, CurrencyModel))
        self.onCurrencyAction = self._addCommand('onCurrencyAction')
        return
