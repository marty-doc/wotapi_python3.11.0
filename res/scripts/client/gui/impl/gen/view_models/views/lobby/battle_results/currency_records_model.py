# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_results.currency_records_item_model import CurrencyRecordsItemModel

class CurrencyRecordsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(CurrencyRecordsModel, self).__init__(properties=properties, commands=commands)
        return

    def getEarned(self):
        return self._getArray(0)

    def setEarned(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getEarnedType():
        return CurrencyRecordsItemModel

    def getExpenses(self):
        return self._getArray(1)

    def setExpenses(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getExpensesType():
        return CurrencyRecordsItemModel

    def getTotal(self):
        return self._getArray(2)

    def setTotal(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getTotalType():
        return CurrencyRecordsItemModel

    def _initialize(self):
        super(CurrencyRecordsModel, self)._initialize()
        self._addArrayProperty('earned', Array())
        self._addArrayProperty('expenses', Array())
        self._addArrayProperty('total', Array())
        return
