# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_purchase_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.balance_model import BalanceModel

class PurchaseState(Enum):
    AVAILABLE = 'available'
    UNAVAILABLE = 'unavailable'
    LOCKED = 'locked'


class HoPurchaseModel(ViewModel):
    __slots__ = ('onBuy', 'onBuyGold')

    def __init__(self, properties=5, commands=2):
        super(HoPurchaseModel, self).__init__(properties=properties, commands=commands)
        return

    def getBalance(self):
        return self._getArray(0)

    def setBalance(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getBalanceType():
        return BalanceModel

    def getCurrency(self):
        return self._getString(1)

    def setCurrency(self, value):
        self._setString(1, value)
        return

    def getPrice(self):
        return self._getNumber(2)

    def setPrice(self, value):
        self._setNumber(2, value)
        return

    def getIsEnough(self):
        return self._getBool(3)

    def setIsEnough(self, value):
        self._setBool(3, value)
        return

    def getPurchaseState(self):
        return PurchaseState(self._getString(4))

    def setPurchaseState(self, value):
        self._setString(4, value.value)
        return

    def _initialize(self):
        super(HoPurchaseModel, self)._initialize()
        self._addArrayProperty('balance', Array())
        self._addStringProperty('currency', '')
        self._addNumberProperty('price', 0)
        self._addBoolProperty('isEnough', False)
        self._addStringProperty('purchaseState')
        self.onBuy = self._addCommand('onBuy')
        self.onBuyGold = self._addCommand('onBuyGold')
        return
