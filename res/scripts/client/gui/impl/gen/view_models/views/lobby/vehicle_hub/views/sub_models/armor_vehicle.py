# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_vehicle.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.armor_vehicle_module import ArmorVehicleModule

class ArmorVehicle(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(ArmorVehicle, self).__init__(properties=properties, commands=commands)
        return

    def getConfigurationTitle(self):
        return self._getResource(0)

    def setConfigurationTitle(self, value):
        self._setResource(0, value)
        return

    def getCurrentTurret(self):
        return self._getNumber(1)

    def setCurrentTurret(self, value):
        self._setNumber(1, value)
        return

    def getCurrentGun(self):
        return self._getNumber(2)

    def setCurrentGun(self, value):
        self._setNumber(2, value)
        return

    def getTurrets(self):
        return self._getArray(3)

    def setTurrets(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getTurretsType():
        return ArmorVehicleModule

    def getGuns(self):
        return self._getArray(4)

    def setGuns(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getGunsType():
        return ArmorVehicleModule

    def _initialize(self):
        super(ArmorVehicle, self)._initialize()
        self._addResourceProperty('configurationTitle', R.invalid())
        self._addNumberProperty('currentTurret', 0)
        self._addNumberProperty('currentGun', 0)
        self._addArrayProperty('turrets', Array())
        self._addArrayProperty('guns', Array())
        return
