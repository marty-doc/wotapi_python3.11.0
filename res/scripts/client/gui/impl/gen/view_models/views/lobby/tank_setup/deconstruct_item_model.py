# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R
from gui.impl.gen.view_models.common.bonuses_model import BonusesModel
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel

class DeconstructItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(DeconstructItemModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicleInfo(self):
        return self._getViewModel(0)

    @staticmethod
    def getVehicleInfoType():
        return VehicleInfoModel

    @property
    def bonuses(self):
        return self._getViewModel(1)

    @staticmethod
    def getBonusesType():
        return BonusesModel

    def getDeviceID(self):
        return self._getNumber(2)

    def setDeviceID(self, value):
        self._setNumber(2, value)
        return

    def getDeviceName(self):
        return self._getString(3)

    def setDeviceName(self, value):
        self._setString(3, value)
        return

    def getDeviceImage(self):
        return self._getResource(4)

    def setDeviceImage(self, value):
        self._setResource(4, value)
        return

    def getDeviceLevel(self):
        return self._getNumber(5)

    def setDeviceLevel(self, value):
        self._setNumber(5, value)
        return

    def getEffect(self):
        return self._getResource(6)

    def setEffect(self, value):
        self._setResource(6, value)
        return

    def getEquipCoinsForDeconstruction(self):
        return self._getNumber(7)

    def setEquipCoinsForDeconstruction(self, value):
        self._setNumber(7, value)
        return

    def getStorageCount(self):
        return self._getNumber(8)

    def setStorageCount(self, value):
        self._setNumber(8, value)
        return

    def getSelectedCount(self):
        return self._getNumber(9)

    def setSelectedCount(self, value):
        self._setNumber(9, value)
        return

    def _initialize(self):
        super(DeconstructItemModel, self)._initialize()
        self._addViewModelProperty('vehicleInfo', VehicleInfoModel())
        self._addViewModelProperty('bonuses', BonusesModel())
        self._addNumberProperty('deviceID', 0)
        self._addStringProperty('deviceName', '')
        self._addResourceProperty('deviceImage', R.invalid())
        self._addNumberProperty('deviceLevel', 1)
        self._addResourceProperty('effect', 1)
        self._addNumberProperty('equipCoinsForDeconstruction', 0)
        self._addNumberProperty('storageCount', 0)
        self._addNumberProperty('selectedCount', 0)
        return
