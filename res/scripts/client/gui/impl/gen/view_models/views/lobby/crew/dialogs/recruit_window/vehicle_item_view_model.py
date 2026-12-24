# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/recruit_window/vehicle_item_view_model.py
from frameworks.wulf import ViewModel

class VehicleItemViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(VehicleItemViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getNumber(0)

    def setId(self, value):
        self._setNumber(0, value)
        return

    def getIsElite(self):
        return self._getBool(1)

    def setIsElite(self, value):
        self._setBool(1, value)
        return

    def getIsIGR(self):
        return self._getBool(2)

    def setIsIGR(self, value):
        self._setBool(2, value)
        return

    def getType(self):
        return self._getString(3)

    def setType(self, value):
        self._setString(3, value)
        return

    def getName(self):
        return self._getString(4)

    def setName(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(VehicleItemViewModel, self)._initialize()
        self._addNumberProperty('id', 0)
        self._addBoolProperty('isElite', False)
        self._addBoolProperty('isIGR', False)
        self._addStringProperty('type', '')
        self._addStringProperty('name', '')
        return
