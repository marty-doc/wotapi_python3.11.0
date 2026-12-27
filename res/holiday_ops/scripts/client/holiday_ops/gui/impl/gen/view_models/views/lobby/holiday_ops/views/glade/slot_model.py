# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/slot_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen import R

class SlotModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(SlotModel, self).__init__(properties=properties, commands=commands)
        return

    def getSlotId(self):
        return self._getNumber(0)

    def setSlotId(self, value):
        self._setNumber(0, value)
        return

    def getToyId(self):
        return self._getNumber(1)

    def setToyId(self, value):
        self._setNumber(1, value)
        return

    def getIcon(self):
        return self._getResource(2)

    def setIcon(self, value):
        self._setResource(2, value)
        return

    def getIsNew(self):
        return self._getBool(3)

    def setIsNew(self, value):
        self._setBool(3, value)
        return

    def getSlotType(self):
        return self._getString(4)

    def setSlotType(self, value):
        self._setString(4, value)
        return

    def getIsLocked(self):
        return self._getBool(5)

    def setIsLocked(self, value):
        self._setBool(5, value)
        return

    def getUnlockLevel(self):
        return self._getNumber(6)

    def setUnlockLevel(self, value):
        self._setNumber(6, value)
        return

    def getIsEmpty(self):
        return self._getBool(7)

    def setIsEmpty(self, value):
        self._setBool(7, value)
        return

    def getNewToys(self):
        return self._getArray(8)

    def setNewToys(self, value):
        self._setArray(8, value)
        return

    @staticmethod
    def getNewToysType():
        return unicode

    def _initialize(self):
        super(SlotModel, self)._initialize()
        self._addNumberProperty('slotId', 0)
        self._addNumberProperty('toyId', 0)
        self._addResourceProperty('icon', R.invalid())
        self._addBoolProperty('isNew', False)
        self._addStringProperty('slotType', 'decoration')
        self._addBoolProperty('isLocked', False)
        self._addNumberProperty('unlockLevel', 0)
        self._addBoolProperty('isEmpty', True)
        self._addArrayProperty('newToys', Array())
        return
