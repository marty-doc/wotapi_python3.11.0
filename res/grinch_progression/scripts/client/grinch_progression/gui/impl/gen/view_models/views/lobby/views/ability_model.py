# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py
from grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums import VehicleRole
from frameworks.wulf import ViewModel

class AbilityModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(AbilityModel, self).__init__(properties=properties, commands=commands)
        return

    def getResourceKey(self):
        return self._getString(0)

    def setResourceKey(self, value):
        self._setString(0, value)
        return

    def getKeyString(self):
        return self._getString(1)

    def setKeyString(self, value):
        self._setString(1, value)
        return

    def getIntCD(self):
        return self._getNumber(2)

    def setIntCD(self, value):
        self._setNumber(2, value)
        return

    def getDescription(self):
        return self._getString(3)

    def setDescription(self, value):
        self._setString(3, value)
        return

    def getRadius(self):
        return self._getNumber(4)

    def setRadius(self, value):
        self._setNumber(4, value)
        return

    def getDuration(self):
        return self._getNumber(5)

    def setDuration(self, value):
        self._setNumber(5, value)
        return

    def getDebuffDuration(self):
        return self._getNumber(6)

    def setDebuffDuration(self, value):
        self._setNumber(6, value)
        return

    def getRole(self):
        return VehicleRole(self._getString(7))

    def setRole(self, value):
        self._setString(7, value.value)
        return

    def getPosition(self):
        return self._getNumber(8)

    def setPosition(self, value):
        self._setNumber(8, value)
        return

    def _initialize(self):
        super(AbilityModel, self)._initialize()
        self._addStringProperty('resourceKey', '')
        self._addStringProperty('keyString', '')
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('description', '')
        self._addNumberProperty('radius', 0)
        self._addNumberProperty('duration', 0)
        self._addNumberProperty('debuffDuration', 0)
        self._addStringProperty('role', VehicleRole.CARRIER.value)
        self._addNumberProperty('position', 0)
        return
