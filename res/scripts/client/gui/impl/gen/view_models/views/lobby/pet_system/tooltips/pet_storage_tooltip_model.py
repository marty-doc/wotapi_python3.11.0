# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/tooltips/pet_storage_tooltip_model.py
from frameworks.wulf import ViewModel

class PetStorageTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(PetStorageTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getPetNameID(self):
        return self._getNumber(0)

    def setPetNameID(self, value):
        self._setNumber(0, value)
        return

    def getPetID(self):
        return self._getNumber(1)

    def setPetID(self, value):
        self._setNumber(1, value)
        return

    def getPetType(self):
        return self._getString(2)

    def setPetType(self, value):
        self._setString(2, value)
        return

    def getBreedName(self):
        return self._getString(3)

    def setBreedName(self, value):
        self._setString(3, value)
        return

    def getBonusName(self):
        return self._getString(4)

    def setBonusName(self, value):
        self._setString(4, value)
        return

    def getBonusValue(self):
        return self._getNumber(5)

    def setBonusValue(self, value):
        self._setNumber(5, value)
        return

    def getTotalBattleCount(self):
        return self._getNumber(6)

    def setTotalBattleCount(self, value):
        self._setNumber(6, value)
        return

    def getCurrentBattleCount(self):
        return self._getNumber(7)

    def setCurrentBattleCount(self, value):
        self._setNumber(7, value)
        return

    def getIsUnsuitableMode(self):
        return self._getBool(8)

    def setIsUnsuitableMode(self, value):
        self._setBool(8, value)
        return

    def _initialize(self):
        super(PetStorageTooltipModel, self)._initialize()
        self._addNumberProperty('petNameID', 0)
        self._addNumberProperty('petID', 0)
        self._addStringProperty('petType', '')
        self._addStringProperty('breedName', '')
        self._addStringProperty('bonusName', '')
        self._addNumberProperty('bonusValue', 0)
        self._addNumberProperty('totalBattleCount', 0)
        self._addNumberProperty('currentBattleCount', 0)
        self._addBoolProperty('isUnsuitableMode', False)
        return
