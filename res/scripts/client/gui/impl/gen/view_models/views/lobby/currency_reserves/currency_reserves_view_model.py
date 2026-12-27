# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/currency_reserves_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.currency_reserves.currency_reserve_model import CurrencyReserveModel

class CurrencyReservesViewModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=4, commands=1):
        super(CurrencyReservesViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def creditReserve(self):
        return self._getViewModel(0)

    @staticmethod
    def getCreditReserveType():
        return CurrencyReserveModel

    @property
    def goldReserve(self):
        return self._getViewModel(1)

    @staticmethod
    def getGoldReserveType():
        return CurrencyReserveModel

    @property
    def freeXpReserve(self):
        return self._getViewModel(2)

    @staticmethod
    def getFreeXpReserveType():
        return CurrencyReserveModel

    def getTimeToOpen(self):
        return self._getNumber(3)

    def setTimeToOpen(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(CurrencyReservesViewModel, self)._initialize()
        self._addViewModelProperty('creditReserve', CurrencyReserveModel())
        self._addViewModelProperty('goldReserve', CurrencyReserveModel())
        self._addViewModelProperty('freeXpReserve', CurrencyReserveModel())
        self._addNumberProperty('timeToOpen', 0)
        self.onClose = self._addCommand('onClose')
        return
