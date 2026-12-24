# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/upgrades_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class UpgradesState(Enum):
    ZERO_UPGRADES = 'zeroUpgrades'
    PARTIAL_UPGRADES = 'partialUpgrades'
    FULL_UPGRADES = 'fullUpgrades'


class UpgradesModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(UpgradesModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return UpgradesState(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getIsSelected(self):
        return self._getBool(1)

    def setIsSelected(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(UpgradesModel, self)._initialize()
        self._addStringProperty('state')
        self._addBoolProperty('isSelected', False)
        return
