# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/challenges/confirmation_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.price_item_model import PriceItemModel

class ConfirmationModel(ViewModel):
    __slots__ = ('confirm', 'cancel')

    def __init__(self, properties=7, commands=2):
        super(ConfirmationModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def price(self):
        return self._getViewModel(0)

    @staticmethod
    def getPriceType():
        return PriceItemModel

    def getChallengeID(self):
        return self._getNumber(1)

    def setChallengeID(self, value):
        self._setNumber(1, value)
        return

    def getChallengeName(self):
        return self._getString(2)

    def setChallengeName(self, value):
        self._setString(2, value)
        return

    def getConfirmationType(self):
        return self._getString(3)

    def setConfirmationType(self, value):
        self._setString(3, value)
        return

    def getIsFreeRestart(self):
        return self._getBool(4)

    def setIsFreeRestart(self, value):
        self._setBool(4, value)
        return

    def getBalance(self):
        return self._getArray(5)

    def setBalance(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getBalanceType():
        return PriceItemModel

    def getIsWalletAvailable(self):
        return self._getBool(6)

    def setIsWalletAvailable(self, value):
        self._setBool(6, value)
        return

    def _initialize(self):
        super(ConfirmationModel, self)._initialize()
        self._addViewModelProperty('price', PriceItemModel())
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('challengeName', '')
        self._addStringProperty('confirmationType', '')
        self._addBoolProperty('isFreeRestart', False)
        self._addArrayProperty('balance', Array())
        self._addBoolProperty('isWalletAvailable', True)
        self.confirm = self._addCommand('confirm')
        self.cancel = self._addCommand('cancel')
        return
