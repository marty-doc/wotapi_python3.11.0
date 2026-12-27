# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_vehicle_module.py
from frameworks.wulf import Array, ViewModel

class ArmorVehicleModule(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(ArmorVehicleModule, self).__init__(properties=properties, commands=commands)
        return

    def getCompactDescr(self):
        return self._getNumber(0)

    def setCompactDescr(self, value):
        self._setNumber(0, value)
        return

    def getLevel(self):
        return self._getNumber(1)

    def setLevel(self, value):
        self._setNumber(1, value)
        return

    def getImage(self):
        return self._getString(2)

    def setImage(self, value):
        self._setString(2, value)
        return

    def getDependencies(self):
        return self._getArray(3)

    def setDependencies(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getDependenciesType():
        return int

    def getMechanics(self):
        return self._getArray(4)

    def setMechanics(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getMechanicsType():
        return unicode

    def _initialize(self):
        super(ArmorVehicleModule, self)._initialize()
        self._addNumberProperty('compactDescr', 0)
        self._addNumberProperty('level', 0)
        self._addStringProperty('image', '')
        self._addArrayProperty('dependencies', Array())
        self._addArrayProperty('mechanics', Array())
        return
