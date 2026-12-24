# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/financial_details_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.battle_results.currency_group_model import CurrencyGroupModel

class FinancialDetailsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(FinancialDetailsModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def earned(self):
        return self._getViewModel(0)

    @staticmethod
    def getEarnedType():
        return CurrencyGroupModel

    @property
    def expenses(self):
        return self._getViewModel(1)

    @staticmethod
    def getExpensesType():
        return CurrencyGroupModel

    @property
    def total(self):
        return self._getViewModel(2)

    @staticmethod
    def getTotalType():
        return CurrencyGroupModel

    @property
    def additional(self):
        return self._getViewModel(3)

    @staticmethod
    def getAdditionalType():
        return CurrencyGroupModel

    def _initialize(self):
        super(FinancialDetailsModel, self)._initialize()
        self._addViewModelProperty('earned', CurrencyGroupModel())
        self._addViewModelProperty('expenses', CurrencyGroupModel())
        self._addViewModelProperty('total', CurrencyGroupModel())
        self._addViewModelProperty('additional', CurrencyGroupModel())
        return
