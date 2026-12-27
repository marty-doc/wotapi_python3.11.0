# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/vehicle_title_view_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class VehicleTypes(Enum):
    NONE = 'none'
    LIGHTTANK = 'lightTank'
    MEDIUMTANK = 'mediumTank'
    HEAVYTANK = 'heavyTank'
    SPG = 'SPG'
    AT_SPG = 'AT-SPG'


class VehicleTitleViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(VehicleTitleViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getLevel(self):
        return self._getString(1)

    def setLevel(self, value):
        self._setString(1, value)
        return

    def getNation(self):
        return self._getString(2)

    def setNation(self, value):
        self._setString(2, value)
        return

    def getIsPremium(self):
        return self._getBool(3)

    def setIsPremium(self, value):
        self._setBool(3, value)
        return

    def getIsElite(self):
        return self._getBool(4)

    def setIsElite(self, value):
        self._setBool(4, value)
        return

    def getIsPremiumIGR(self):
        return self._getBool(5)

    def setIsPremiumIGR(self, value):
        self._setBool(5, value)
        return

    def getVehicleType(self):
        return VehicleTypes(self._getString(6))

    def setVehicleType(self, value):
        self._setString(6, value.value)
        return

    def _initialize(self):
        super(VehicleTitleViewModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addStringProperty('level', '')
        self._addStringProperty('nation', '')
        self._addBoolProperty('isPremium', False)
        self._addBoolProperty('isElite', False)
        self._addBoolProperty('isPremiumIGR', False)
        self._addStringProperty('vehicleType')
        return
