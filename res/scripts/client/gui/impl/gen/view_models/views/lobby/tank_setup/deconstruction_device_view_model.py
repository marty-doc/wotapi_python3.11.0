# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruction_device_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel
from gui.impl.gen.view_models.views.lobby.tank_setup.deconstruct_item_model import DeconstructItemModel

class DeconstructionDeviceViewModel(ViewModel):
    __slots__ = ('onOkClick', 'onCloseClick', 'onModuleAdd', 'onModuleReduce')

    def __init__(self, properties=7, commands=4):
        super(DeconstructionDeviceViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def currentVehicleInfo(self):
        return self._getViewModel(0)

    @staticmethod
    def getCurrentVehicleInfoType():
        return VehicleInfoModel

    def getEquipCoinsOnAccount(self):
        return self._getNumber(1)

    def setEquipCoinsOnAccount(self, value):
        self._setNumber(1, value)
        return

    def getEquipCoinsForDeconstruction(self):
        return self._getNumber(2)

    def setEquipCoinsForDeconstruction(self, value):
        self._setNumber(2, value)
        return

    def getEquipCoinsNeededForUpgrade(self):
        return self._getNumber(3)

    def setEquipCoinsNeededForUpgrade(self, value):
        self._setNumber(3, value)
        return

    def getDeviceForUpgradeName(self):
        return self._getString(4)

    def setDeviceForUpgradeName(self, value):
        self._setString(4, value)
        return

    def getModulesInStorage(self):
        return self._getArray(5)

    def setModulesInStorage(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getModulesInStorageType():
        return DeconstructItemModel

    def getModulesOnVehicles(self):
        return self._getArray(6)

    def setModulesOnVehicles(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getModulesOnVehiclesType():
        return DeconstructItemModel

    def _initialize(self):
        super(DeconstructionDeviceViewModel, self)._initialize()
        self._addViewModelProperty('currentVehicleInfo', VehicleInfoModel())
        self._addNumberProperty('equipCoinsOnAccount', 0)
        self._addNumberProperty('equipCoinsForDeconstruction', 0)
        self._addNumberProperty('equipCoinsNeededForUpgrade', 0)
        self._addStringProperty('deviceForUpgradeName', '')
        self._addArrayProperty('modulesInStorage', Array())
        self._addArrayProperty('modulesOnVehicles', Array())
        self.onOkClick = self._addCommand('onOkClick')
        self.onCloseClick = self._addCommand('onCloseClick')
        self.onModuleAdd = self._addCommand('onModuleAdd')
        self.onModuleReduce = self._addCommand('onModuleReduce')
        return
