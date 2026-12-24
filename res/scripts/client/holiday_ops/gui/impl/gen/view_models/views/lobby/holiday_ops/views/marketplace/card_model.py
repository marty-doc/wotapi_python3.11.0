# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/card_model.py
from frameworks.wulf import ViewModel

class CardModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(CardModel, self).__init__(properties=properties, commands=commands)
        return

    def getKitIndex(self):
        return self._getNumber(0)

    def setKitIndex(self, value):
        self._setNumber(0, value)
        return

    def getKitState(self):
        return self._getString(1)

    def setKitState(self, value):
        self._setString(1, value)
        return

    def getKitName(self):
        return self._getString(2)

    def setKitName(self, value):
        self._setString(2, value)
        return

    def getDiscount(self):
        return self._getNumber(3)

    def setDiscount(self, value):
        self._setNumber(3, value)
        return

    def getCurrentToysCount(self):
        return self._getNumber(4)

    def setCurrentToysCount(self, value):
        self._setNumber(4, value)
        return

    def getTotalToysCount(self):
        return self._getNumber(5)

    def setTotalToysCount(self, value):
        self._setNumber(5, value)
        return

    def getInDepotCount(self):
        return self._getNumber(6)

    def setInDepotCount(self, value):
        self._setNumber(6, value)
        return

    def _initialize(self):
        super(CardModel, self)._initialize()
        self._addNumberProperty('kitIndex', 0)
        self._addStringProperty('kitState', '')
        self._addStringProperty('kitName', '')
        self._addNumberProperty('discount', 0)
        self._addNumberProperty('currentToysCount', 0)
        self._addNumberProperty('totalToysCount', 0)
        self._addNumberProperty('inDepotCount', 0)
        return
