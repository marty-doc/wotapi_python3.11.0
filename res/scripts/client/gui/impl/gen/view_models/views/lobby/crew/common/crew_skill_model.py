# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py
from gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model import SkillModel

class CrewSkillModel(SkillModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(CrewSkillModel, self).__init__(properties=properties, commands=commands)
        return

    def getCustomName(self):
        return self._getString(7)

    def setCustomName(self, value):
        self._setString(7, value)
        return

    def _initialize(self):
        super(CrewSkillModel, self)._initialize()
        self._addStringProperty('customName', '')
        return
