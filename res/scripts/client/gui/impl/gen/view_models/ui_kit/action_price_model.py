# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/ui_kit/action_price_model.py
from frameworks.wulf import ViewModel

class ActionPriceModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=18, commands=0):
        super(ActionPriceModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getIsEnough(self):
        return self._getBool(1)

    def setIsEnough(self, value):
        self._setBool(1, value)
        return

    def getIsWithAction(self):
        return self._getBool(2)

    def setIsWithAction(self, value):
        self._setBool(2, value)
        return

    def getAction(self):
        return self._getNumber(3)

    def setAction(self, value):
        self._setNumber(3, value)
        return

    def getDefPrice(self):
        return self._getString(4)

    def setDefPrice(self, value):
        self._setString(4, value)
        return

    def getPrice(self):
        return self._getString(5)

    def setPrice(self, value):
        self._setString(5, value)
        return

    def getIsFree(self):
        return self._getBool(6)

    def setIsFree(self, value):
        self._setBool(6, value)
        return

    def getFontNotEnoughIsEnabled(self):
        return self._getBool(7)

    def setFontNotEnoughIsEnabled(self, value):
        self._setBool(7, value)
        return

    def getTooltipType(self):
        return self._getString(8)

    def setTooltipType(self, value):
        self._setString(8, value)
        return

    def getKey(self):
        return self._getString(9)

    def setKey(self, value):
        self._setString(9, value)
        return

    def getNewCredits(self):
        return self._getNumber(10)

    def setNewCredits(self, value):
        self._setNumber(10, value)
        return

    def getNewGold(self):
        return self._getNumber(11)

    def setNewGold(self, value):
        self._setNumber(11, value)
        return

    def getNewCrystal(self):
        return self._getNumber(12)

    def setNewCrystal(self, value):
        self._setNumber(12, value)
        return

    def getOldCredits(self):
        return self._getNumber(13)

    def setOldCredits(self, value):
        self._setNumber(13, value)
        return

    def getOldGold(self):
        return self._getNumber(14)

    def setOldGold(self, value):
        self._setNumber(14, value)
        return

    def getOldCrystal(self):
        return self._getNumber(15)

    def setOldCrystal(self, value):
        self._setNumber(15, value)
        return

    def getIsBuying(self):
        return self._getBool(16)

    def setIsBuying(self, value):
        self._setBool(16, value)
        return

    def getShowOldValue(self):
        return self._getBool(17)

    def setShowOldValue(self, value):
        self._setBool(17, value)
        return

    def _initialize(self):
        super(ActionPriceModel, self)._initialize()
        self._addStringProperty('type', 'gold')
        self._addBoolProperty('isEnough', False)
        self._addBoolProperty('isWithAction', False)
        self._addNumberProperty('action', 0)
        self._addStringProperty('defPrice', '')
        self._addStringProperty('price', '')
        self._addBoolProperty('isFree', False)
        self._addBoolProperty('fontNotEnoughIsEnabled', True)
        self._addStringProperty('tooltipType', 'economics')
        self._addStringProperty('key', '')
        self._addNumberProperty('newCredits', 0)
        self._addNumberProperty('newGold', 0)
        self._addNumberProperty('newCrystal', 0)
        self._addNumberProperty('oldCredits', 0)
        self._addNumberProperty('oldGold', 0)
        self._addNumberProperty('oldCrystal', 0)
        self._addBoolProperty('isBuying', True)
        self._addBoolProperty('showOldValue', False)
        return
