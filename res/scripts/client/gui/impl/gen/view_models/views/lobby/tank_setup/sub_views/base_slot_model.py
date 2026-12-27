# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.common.price_model import PriceModel
from gui.impl.gen.view_models.views.lobby.tank_setup.common.specializations_model import SpecializationsModel

class BaseSlotModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=21, commands=0):
        super(BaseSlotModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def price(self):
        return self._getViewModel(0)

    @staticmethod
    def getPriceType():
        return PriceModel

    @property
    def specializations(self):
        return self._getViewModel(1)

    @staticmethod
    def getSpecializationsType():
        return SpecializationsModel

    def getName(self):
        return self._getString(2)

    def setName(self, value):
        self._setString(2, value)
        return

    def getIntCD(self):
        return self._getNumber(3)

    def setIntCD(self, value):
        self._setNumber(3, value)
        return

    def getImageName(self):
        return self._getString(4)

    def setImageName(self, value):
        self._setString(4, value)
        return

    def getItemsInStorage(self):
        return self._getNumber(5)

    def setItemsInStorage(self, value):
        self._setNumber(5, value)
        return

    def getItemsInVehicle(self):
        return self._getNumber(6)

    def setItemsInVehicle(self, value):
        self._setNumber(6, value)
        return

    def getItemTypeID(self):
        return self._getNumber(7)

    def setItemTypeID(self, value):
        self._setNumber(7, value)
        return

    def getIsMounted(self):
        return self._getBool(8)

    def setIsMounted(self, value):
        self._setBool(8, value)
        return

    def getIsMountedMoreThanOne(self):
        return self._getBool(9)

    def setIsMountedMoreThanOne(self, value):
        self._setBool(9, value)
        return

    def getIsMountedInOtherSetup(self):
        return self._getBool(10)

    def setIsMountedInOtherSetup(self, value):
        self._setBool(10, value)
        return

    def getIsDisabled(self):
        return self._getBool(11)

    def setIsDisabled(self, value):
        self._setBool(11, value)
        return

    def getIsVisible(self):
        return self._getBool(12)

    def setIsVisible(self, value):
        self._setBool(12, value)
        return

    def getInstalledSlotId(self):
        return self._getNumber(13)

    def setInstalledSlotId(self, value):
        self._setNumber(13, value)
        return

    def getItemInstalledSetupIdx(self):
        return self._getNumber(14)

    def setItemInstalledSetupIdx(self, value):
        self._setNumber(14, value)
        return

    def getItemInstalledSetupSlotIdx(self):
        return self._getNumber(15)

    def setItemInstalledSetupSlotIdx(self, value):
        self._setNumber(15, value)
        return

    def getIsLocked(self):
        return self._getBool(16)

    def setIsLocked(self, value):
        self._setBool(16, value)
        return

    def getIsFreeToDemount(self):
        return self._getBool(17)

    def setIsFreeToDemount(self, value):
        self._setBool(17, value)
        return

    def getLockReason(self):
        return self._getString(18)

    def setLockReason(self, value):
        self._setString(18, value)
        return

    def getOverlayType(self):
        return self._getString(19)

    def setOverlayType(self, value):
        self._setString(19, value)
        return

    def getHighlightType(self):
        return self._getString(20)

    def setHighlightType(self, value):
        self._setString(20, value)
        return

    def _initialize(self):
        super(BaseSlotModel, self)._initialize()
        self._addViewModelProperty('price', PriceModel())
        self._addViewModelProperty('specializations', SpecializationsModel())
        self._addStringProperty('name', '')
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('imageName', '')
        self._addNumberProperty('itemsInStorage', 0)
        self._addNumberProperty('itemsInVehicle', 0)
        self._addNumberProperty('itemTypeID', 0)
        self._addBoolProperty('isMounted', False)
        self._addBoolProperty('isMountedMoreThanOne', False)
        self._addBoolProperty('isMountedInOtherSetup', False)
        self._addBoolProperty('isDisabled', False)
        self._addBoolProperty('isVisible', True)
        self._addNumberProperty('installedSlotId', -1)
        self._addNumberProperty('itemInstalledSetupIdx', -1)
        self._addNumberProperty('itemInstalledSetupSlotIdx', -1)
        self._addBoolProperty('isLocked', False)
        self._addBoolProperty('isFreeToDemount', False)
        self._addStringProperty('lockReason', '')
        self._addStringProperty('overlayType', '')
        self._addStringProperty('highlightType', '')
        return
