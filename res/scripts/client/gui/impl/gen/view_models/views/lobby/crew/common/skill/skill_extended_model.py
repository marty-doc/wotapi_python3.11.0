# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_extended_model.py
from gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model import SkillModel

class SkillExtendedModel(SkillModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(SkillExtendedModel, self).__init__(properties=properties, commands=commands)
        return

    def getUserName(self):
        return self._getString(7)

    def setUserName(self, value):
        self._setString(7, value)
        return

    def getDescription(self):
        return self._getString(8)

    def setDescription(self, value):
        self._setString(8, value)
        return

    def _initialize(self):
        super(SkillExtendedModel, self)._initialize()
        self._addStringProperty('userName', '')
        self._addStringProperty('description', '')
        return
