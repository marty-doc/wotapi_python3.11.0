# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_reroll_model.py
from frameworks.wulf import ViewModel

class BoxRerollModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(BoxRerollModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsAvailable(self):
        return self._getBool(0)

    def setIsAvailable(self, value):
        self._setBool(0, value)
        return

    def getIsEnoughMoney(self):
        return self._getBool(1)

    def setIsEnoughMoney(self, value):
        self._setBool(1, value)
        return

    def getCurrency(self):
        return self._getString(2)

    def setCurrency(self, value):
        self._setString(2, value)
        return

    def getPrice(self):
        return self._getNumber(3)

    def setPrice(self, value):
        self._setNumber(3, value)
        return

    def getAttemptsLeft(self):
        return self._getNumber(4)

    def setAttemptsLeft(self, value):
        self._setNumber(4, value)
        return

    def getHasSpecialReward(self):
        return self._getBool(5)

    def setHasSpecialReward(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(BoxRerollModel, self)._initialize()
        self._addBoolProperty('isAvailable', False)
        self._addBoolProperty('isEnoughMoney', False)
        self._addStringProperty('currency', '')
        self._addNumberProperty('price', 0)
        self._addNumberProperty('attemptsLeft', 0)
        self._addBoolProperty('hasSpecialReward', False)
        return
