# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tank_change_vehicle_model.py
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class TankChangeVehicleModel(VehicleModel):
    __slots__ = ()

    def __init__(self, properties=15, commands=0):
        super(TankChangeVehicleModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsInInventory(self):
        return self._getBool(10)

    def setIsInInventory(self, value):
        self._setBool(10, value)
        return

    def getIsElite(self):
        return self._getBool(11)

    def setIsElite(self, value):
        self._setBool(11, value)
        return

    def getIsSelected(self):
        return self._getBool(12)

    def setIsSelected(self, value):
        self._setBool(12, value)
        return

    def getIsTrainingAvailable(self):
        return self._getBool(13)

    def setIsTrainingAvailable(self, value):
        self._setBool(13, value)
        return

    def getIsWotPlusVehicle(self):
        return self._getBool(14)

    def setIsWotPlusVehicle(self, value):
        self._setBool(14, value)
        return

    def _initialize(self):
        super(TankChangeVehicleModel, self)._initialize()
        self._addBoolProperty('isInInventory', False)
        self._addBoolProperty('isElite', False)
        self._addBoolProperty('isSelected', False)
        self._addBoolProperty('isTrainingAvailable', False)
        self._addBoolProperty('isWotPlusVehicle', False)
        return
