# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py
from frameworks.wulf import Array, ViewModel
from frontline.gui.impl.gen.view_models.views.lobby.components.loadout.battle_ability_level_model import BattleAbilityLevelModel

class BattleAbilityDetails(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(BattleAbilityDetails, self).__init__(properties=properties, commands=commands)
        return

    def getIntCD(self):
        return self._getNumber(0)

    def setIntCD(self, value):
        self._setNumber(0, value)
        return

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getCategory(self):
        return self._getString(2)

    def setCategory(self, value):
        self._setString(2, value)
        return

    def getDescription(self):
        return self._getString(3)

    def setDescription(self, value):
        self._setString(3, value)
        return

    def getSelectedLevel(self):
        return self._getNumber(4)

    def setSelectedLevel(self, value):
        self._setNumber(4, value)
        return

    def getIsActivated(self):
        return self._getBool(5)

    def setIsActivated(self, value):
        self._setBool(5, value)
        return

    def getLevelInfos(self):
        return self._getArray(6)

    def setLevelInfos(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getLevelInfosType():
        return BattleAbilityLevelModel

    def _initialize(self):
        super(BattleAbilityDetails, self)._initialize()
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('name', '')
        self._addStringProperty('category', '')
        self._addStringProperty('description', '')
        self._addNumberProperty('selectedLevel', 0)
        self._addBoolProperty('isActivated', False)
        self._addArrayProperty('levelInfos', Array())
        return
