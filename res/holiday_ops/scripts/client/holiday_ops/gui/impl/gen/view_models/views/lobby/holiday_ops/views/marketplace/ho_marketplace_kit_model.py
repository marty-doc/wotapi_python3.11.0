# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/ho_marketplace_kit_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model import RewardsModel

class HoMarketplaceKitModel(ViewModel):
    __slots__ = ('onBuy', 'onSwitchResource', 'onOpenStyle')

    def __init__(self, properties=9, commands=3):
        super(HoMarketplaceKitModel, self).__init__(properties=properties, commands=commands)
        return

    def getRewards(self):
        return self._getArray(0)

    def setRewards(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getRewardsType():
        return RewardsModel

    def getResources(self):
        return self._getArray(1)

    def setResources(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getResourcesType():
        return unicode

    def getCurrentResource(self):
        return self._getString(2)

    def setCurrentResource(self, value):
        self._setString(2, value)
        return

    def getPrice(self):
        return self._getNumber(3)

    def setPrice(self, value):
        self._setNumber(3, value)
        return

    def getPriceWithDiscount(self):
        return self._getNumber(4)

    def setPriceWithDiscount(self, value):
        self._setNumber(4, value)
        return

    def getNotEnoughResource(self):
        return self._getBool(5)

    def setNotEnoughResource(self, value):
        self._setBool(5, value)
        return

    def getDiscount(self):
        return self._getNumber(6)

    def setDiscount(self, value):
        self._setNumber(6, value)
        return

    def getStyleOnVehicle(self):
        return self._getString(7)

    def setStyleOnVehicle(self, value):
        self._setString(7, value)
        return

    def getInDepotCount(self):
        return self._getNumber(8)

    def setInDepotCount(self, value):
        self._setNumber(8, value)
        return

    def _initialize(self):
        super(HoMarketplaceKitModel, self)._initialize()
        self._addArrayProperty('rewards', Array())
        self._addArrayProperty('resources', Array())
        self._addStringProperty('currentResource', '')
        self._addNumberProperty('price', 0)
        self._addNumberProperty('priceWithDiscount', 0)
        self._addBoolProperty('notEnoughResource', False)
        self._addNumberProperty('discount', 0)
        self._addStringProperty('styleOnVehicle', '')
        self._addNumberProperty('inDepotCount', 0)
        self.onBuy = self._addCommand('onBuy')
        self.onSwitchResource = self._addCommand('onSwitchResource')
        self.onOpenStyle = self._addCommand('onOpenStyle')
        return
