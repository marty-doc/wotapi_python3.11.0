# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/promotion_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel

class PromoBonus(Enum):
    BONDS = 'bonds'
    TANKXP = 'tankXP'
    CREDITS = 'credits'
    CREW = 'crew'
    EVENTS = 'events'
    SHOWOFF = 'showoff'


class PromotionModel(ViewModel):
    __slots__ = ('onChallengeSelect', 'onPurchaseSelect')

    def __init__(self, properties=5, commands=2):
        super(PromotionModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsPromotionEnabled(self):
        return self._getBool(0)

    def setIsPromotionEnabled(self, value):
        self._setBool(0, value)
        return

    def getPromotionBonuses(self):
        return self._getArray(1)

    def setPromotionBonuses(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getPromotionBonusesType():
        return unicode

    def getIsChallengeButtonEnabled(self):
        return self._getBool(2)

    def setIsChallengeButtonEnabled(self, value):
        self._setBool(2, value)
        return

    def getIsPurchaseButtonEnabled(self):
        return self._getBool(3)

    def setIsPurchaseButtonEnabled(self, value):
        self._setBool(3, value)
        return

    def getPromotionPluginPath(self):
        return self._getString(4)

    def setPromotionPluginPath(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(PromotionModel, self)._initialize()
        self._addBoolProperty('isPromotionEnabled', True)
        self._addArrayProperty('promotionBonuses', Array())
        self._addBoolProperty('isChallengeButtonEnabled', True)
        self._addBoolProperty('isPurchaseButtonEnabled', True)
        self._addStringProperty('promotionPluginPath', '')
        self.onChallengeSelect = self._addCommand('onChallengeSelect')
        self.onPurchaseSelect = self._addCommand('onPurchaseSelect')
        return
