# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/ho_marketplace_view_model.py
from enum import Enum
from frameworks.wulf import Array
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.base.ho_scene_rotatable_view import HoSceneRotatableView
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.card_groups_model import CardGroupsModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.ho_marketplace_kit_model import HoMarketplaceKitModel

class KitState(Enum):
    RECEIVED = 'received'
    AVAILABLE = 'available'
    UNAVAILABLE = 'unavailable'


class VehicleState(Enum):
    DEFAULT = 'default'
    NOT_IN_INVENTORY = 'notInInventory'
    BROKEN = 'broken'
    IN_BATTLE = 'inBattle'
    IN_UNIT = 'inUnit'
    CUSTOMIZATION_UNAVAILABLE = 'customizationUnavailable'


class HoMarketplaceViewModel(HoSceneRotatableView):
    __slots__ = ('onSwitchKit', 'onBannerClosed')

    def __init__(self, properties=13, commands=4):
        super(HoMarketplaceViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def kit(self):
        return self._getViewModel(1)

    @staticmethod
    def getKitType():
        return HoMarketplaceKitModel

    def getCurrentTabName(self):
        return self._getString(2)

    def setCurrentTabName(self, value):
        self._setString(2, value)
        return

    def getCurrentYear(self):
        return self._getString(3)

    def setCurrentYear(self, value):
        self._setString(3, value)
        return

    def getKitState(self):
        return KitState(self._getString(4))

    def setKitState(self, value):
        self._setString(4, value.value)
        return

    def getCurrentKitName(self):
        return self._getString(5)

    def setCurrentKitName(self, value):
        self._setString(5, value)
        return

    def getIsInteractive(self):
        return self._getBool(6)

    def setIsInteractive(self, value):
        self._setBool(6, value)
        return

    def getIsVehicleCustomizationEnabled(self):
        return self._getBool(7)

    def setIsVehicleCustomizationEnabled(self, value):
        self._setBool(7, value)
        return

    def getVehicleState(self):
        return VehicleState(self._getString(8))

    def setVehicleState(self, value):
        self._setString(8, value.value)
        return

    def getCardGroups(self):
        return self._getArray(9)

    def setCardGroups(self, value):
        self._setArray(9, value)
        return

    @staticmethod
    def getCardGroupsType():
        return CardGroupsModel

    def getIsWalletAvailable(self):
        return self._getBool(10)

    def setIsWalletAvailable(self, value):
        self._setBool(10, value)
        return

    def getPrevNYLevel(self):
        return self._getNumber(11)

    def setPrevNYLevel(self, value):
        self._setNumber(11, value)
        return

    def getIsBannerVisible(self):
        return self._getBool(12)

    def setIsBannerVisible(self, value):
        self._setBool(12, value)
        return

    def _initialize(self):
        super(HoMarketplaceViewModel, self)._initialize()
        self._addViewModelProperty('kit', HoMarketplaceKitModel())
        self._addStringProperty('currentTabName', 'ny22')
        self._addStringProperty('currentYear', '')
        self._addStringProperty('kitState')
        self._addStringProperty('currentKitName', '')
        self._addBoolProperty('isInteractive', True)
        self._addBoolProperty('isVehicleCustomizationEnabled', True)
        self._addStringProperty('vehicleState')
        self._addArrayProperty('cardGroups', Array())
        self._addBoolProperty('isWalletAvailable', False)
        self._addNumberProperty('prevNYLevel', 0)
        self._addBoolProperty('isBannerVisible', False)
        self.onSwitchKit = self._addCommand('onSwitchKit')
        self.onBannerClosed = self._addCommand('onBannerClosed')
        return
