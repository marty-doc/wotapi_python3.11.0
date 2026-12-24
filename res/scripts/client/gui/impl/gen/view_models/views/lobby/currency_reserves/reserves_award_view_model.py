# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/reserves_award_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class ReservesAwardViewModel(ViewModel):
    __slots__ = ('onClose', 'onPremiumAccountExtend', 'onSubscriptionExtend')

    def __init__(self, properties=3, commands=3):
        super(ReservesAwardViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getRewards(self):
        return self._getArray(0)

    def setRewards(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getRewardsType():
        return IconBonusModel

    def getShowCreditWarning(self):
        return self._getBool(1)

    def setShowCreditWarning(self, value):
        self._setBool(1, value)
        return

    def getShowGoldWarning(self):
        return self._getBool(2)

    def setShowGoldWarning(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(ReservesAwardViewModel, self)._initialize()
        self._addArrayProperty('rewards', Array())
        self._addBoolProperty('showCreditWarning', False)
        self._addBoolProperty('showGoldWarning', False)
        self.onClose = self._addCommand('onClose')
        self.onPremiumAccountExtend = self._addCommand('onPremiumAccountExtend')
        self.onSubscriptionExtend = self._addCommand('onSubscriptionExtend')
        return
