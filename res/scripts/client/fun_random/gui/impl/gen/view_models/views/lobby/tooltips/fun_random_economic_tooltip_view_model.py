# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_economic_tooltip_view_model.py
from enum import Enum
from gui.impl.gen.view_models.views.lobby.battle_results.financial_details_model import FinancialDetailsModel

class CurrencyType(Enum):
    CREDITS = 'credits'
    GOLD = 'gold'
    CRYSTALS = 'crystal'
    XP = 'xp'
    FREE_XP = 'freeXP'
    TANKMEN_XP = 'tankmenXP'


class FunRandomEconomicTooltipViewModel(FinancialDetailsModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(FunRandomEconomicTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrencyType(self):
        return CurrencyType(self._getString(4))

    def setCurrencyType(self, value):
        self._setString(4, value.value)
        return

    def getPremiumAdvertising(self):
        return self._getString(5)

    def setPremiumAdvertising(self, value):
        self._setString(5, value)
        return

    def _initialize(self):
        super(FunRandomEconomicTooltipViewModel, self)._initialize()
        self._addStringProperty('currencyType')
        self._addStringProperty('premiumAdvertising', '')
        return
