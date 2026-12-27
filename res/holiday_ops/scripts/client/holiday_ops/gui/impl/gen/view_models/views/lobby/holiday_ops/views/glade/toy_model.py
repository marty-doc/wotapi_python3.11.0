# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/toy_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class SlotState(Enum):
    UNAVAILABLE = 'unavailable'
    AVAILABLE = 'available'
    SELECTED = 'selected'
    DISABLED = 'disabled'
    LOCKED = 'locked'


class SlotType(Enum):
    DECORATION = 'decoration'
    SACKOWNER = 'sackOwner'


class ToyModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(ToyModel, self).__init__(properties=properties, commands=commands)
        return

    def getToyID(self):
        return self._getNumber(0)

    def setToyID(self, value):
        self._setNumber(0, value)
        return

    def getIcon(self):
        return self._getString(1)

    def setIcon(self, value):
        self._setString(1, value)
        return

    def getIsNew(self):
        return self._getBool(2)

    def setIsNew(self, value):
        self._setBool(2, value)
        return

    def getSlotType(self):
        return SlotType(self._getString(3))

    def setSlotType(self, value):
        self._setString(3, value.value)
        return

    def getState(self):
        return SlotState(self._getString(4))

    def setState(self, value):
        self._setString(4, value.value)
        return

    def getDropSource(self):
        return self._getString(5)

    def setDropSource(self, value):
        self._setString(5, value)
        return

    def _initialize(self):
        super(ToyModel, self)._initialize()
        self._addNumberProperty('toyID', 0)
        self._addStringProperty('icon', '')
        self._addBoolProperty('isNew', False)
        self._addStringProperty('slotType')
        self._addStringProperty('state')
        self._addStringProperty('dropSource', '')
        return
