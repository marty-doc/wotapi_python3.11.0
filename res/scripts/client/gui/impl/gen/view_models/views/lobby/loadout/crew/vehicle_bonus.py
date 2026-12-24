# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/crew/vehicle_bonus.py
from frameworks.wulf import ViewModel

class VehicleBonus(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(VehicleBonus, self).__init__(properties=properties, commands=commands)
        return

    def getEquipment(self):
        return self._getReal(0)

    def setEquipment(self, value):
        self._setReal(0, value)
        return

    def getBrotherhood(self):
        return self._getReal(1)

    def setBrotherhood(self, value):
        self._setReal(1, value)
        return

    def getOptDevices(self):
        return self._getReal(2)

    def setOptDevices(self, value):
        self._setReal(2, value)
        return

    def getCommander(self):
        return self._getReal(3)

    def setCommander(self, value):
        self._setReal(3, value)
        return

    def getBattleBooster(self):
        return self._getReal(4)

    def setBattleBooster(self, value):
        self._setReal(4, value)
        return

    def _initialize(self):
        super(VehicleBonus, self)._initialize()
        self._addRealProperty('equipment', 0.0)
        self._addRealProperty('brotherhood', 0.0)
        self._addRealProperty('optDevices', 0.0)
        self._addRealProperty('commander', 0.0)
        self._addRealProperty('battleBooster', 0.0)
        return
