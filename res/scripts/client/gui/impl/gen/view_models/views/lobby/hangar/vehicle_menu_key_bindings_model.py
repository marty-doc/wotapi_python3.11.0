# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_key_bindings_model.py
from frameworks.wulf import ViewModel

class VehicleMenuKeyBindingsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(VehicleMenuKeyBindingsModel, self).__init__(properties=properties, commands=commands)
        return

    def getRetrainCrew(self):
        return self._getNumber(0)

    def setRetrainCrew(self, value):
        self._setNumber(0, value)
        return

    def getQuickTraining(self):
        return self._getNumber(1)

    def setQuickTraining(self, value):
        self._setNumber(1, value)
        return

    def getReturnCrew(self):
        return self._getNumber(2)

    def setReturnCrew(self, value):
        self._setNumber(2, value)
        return

    def getAboutVehicle(self):
        return self._getNumber(3)

    def setAboutVehicle(self, value):
        self._setNumber(3, value)
        return

    def getUpgrades(self):
        return self._getNumber(4)

    def setUpgrades(self, value):
        self._setNumber(4, value)
        return

    def getCompare(self):
        return self._getNumber(5)

    def setCompare(self, value):
        self._setNumber(5, value)
        return

    def getResearch(self):
        return self._getNumber(6)

    def setResearch(self, value):
        self._setNumber(6, value)
        return

    def getArmor(self):
        return self._getNumber(7)

    def setArmor(self, value):
        self._setNumber(7, value)
        return

    def getQuickService(self):
        return self._getNumber(8)

    def setQuickService(self, value):
        self._setNumber(8, value)
        return

    def getCustomization(self):
        return self._getNumber(9)

    def setCustomization(self, value):
        self._setNumber(9, value)
        return

    def _initialize(self):
        super(VehicleMenuKeyBindingsModel, self)._initialize()
        self._addNumberProperty('retrainCrew', 0)
        self._addNumberProperty('quickTraining', 0)
        self._addNumberProperty('returnCrew', 0)
        self._addNumberProperty('aboutVehicle', 0)
        self._addNumberProperty('upgrades', 0)
        self._addNumberProperty('compare', 0)
        self._addNumberProperty('research', 0)
        self._addNumberProperty('armor', 0)
        self._addNumberProperty('quickService', 0)
        self._addNumberProperty('customization', 0)
        return
