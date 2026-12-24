# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/character_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_pass.skill_model import SkillModel

class CharacterModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(CharacterModel, self).__init__(properties=properties, commands=commands)
        return

    def getTankman(self):
        return self._getString(0)

    def setTankman(self, value):
        self._setString(0, value)
        return

    def getIcon(self):
        return self._getString(1)

    def setIcon(self, value):
        self._setString(1, value)
        return

    def getSkills(self):
        return self._getArray(2)

    def setSkills(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getSkillsType():
        return SkillModel

    def getTooltipId(self):
        return self._getString(3)

    def setTooltipId(self, value):
        self._setString(3, value)
        return

    def getGroupName(self):
        return self._getString(4)

    def setGroupName(self, value):
        self._setString(4, value)
        return

    def getHasVoice(self):
        return self._getBool(5)

    def setHasVoice(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(CharacterModel, self)._initialize()
        self._addStringProperty('tankman', '')
        self._addStringProperty('icon', '')
        self._addArrayProperty('skills', Array())
        self._addStringProperty('tooltipId', '')
        self._addStringProperty('groupName', '')
        self._addBoolProperty('hasVoice', False)
        return
