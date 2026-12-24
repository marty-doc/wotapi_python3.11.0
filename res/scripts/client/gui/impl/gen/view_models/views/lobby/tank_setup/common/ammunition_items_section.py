# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot import BaseAmmunitionSlot

class AmmunitionItemsSection(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(AmmunitionItemsSection, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getVehicle(self):
        return self._getString(2)

    def setVehicle(self, value):
        self._setString(2, value)
        return

    def getVehicleType(self):
        return self._getString(3)

    def setVehicleType(self, value):
        self._setString(3, value)
        return

    def getNewItemsCount(self):
        return self._getNumber(4)

    def setNewItemsCount(self, value):
        self._setNumber(4, value)
        return

    def getSlots(self):
        return self._getArray(5)

    def setSlots(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getSlotsType():
        return BaseAmmunitionSlot

    def _initialize(self):
        super(AmmunitionItemsSection, self)._initialize()
        self._addStringProperty('type', '')
        self._addStringProperty('name', '')
        self._addStringProperty('vehicle', '')
        self._addStringProperty('vehicleType', '')
        self._addNumberProperty('newItemsCount', 0)
        self._addArrayProperty('slots', Array())
        return
