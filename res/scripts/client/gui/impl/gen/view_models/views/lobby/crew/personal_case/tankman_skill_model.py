# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py
from enum import Enum
from gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model import SkillExtendedModel

class AnimationType(Enum):
    NONE = 'none'
    UNLOCKED = 'unlocked'
    SELECTED = 'selected'


class TankmanSkillModel(SkillExtendedModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(TankmanSkillModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsDisabled(self):
        return self._getBool(9)

    def setIsDisabled(self, value):
        self._setBool(9, value)
        return

    def getIsLocked(self):
        return self._getBool(10)

    def setIsLocked(self, value):
        self._setBool(10, value)
        return

    def getAnimationType(self):
        return AnimationType(self._getString(11))

    def setAnimationType(self, value):
        self._setString(11, value.value)
        return

    def _initialize(self):
        super(TankmanSkillModel, self)._initialize()
        self._addBoolProperty('isDisabled', False)
        self._addBoolProperty('isLocked', False)
        self._addStringProperty('animationType', AnimationType.NONE.value)
        return
