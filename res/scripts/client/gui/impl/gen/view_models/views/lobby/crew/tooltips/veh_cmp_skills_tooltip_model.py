# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/veh_cmp_skills_tooltip_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.crew.tooltips.skills_by_role import SkillsByRole

class VehCmpSkillsTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(VehCmpSkillsTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getSkills(self):
        return self._getArray(0)

    def setSkills(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getSkillsType():
        return SkillsByRole

    def _initialize(self):
        super(VehCmpSkillsTooltipModel, self)._initialize()
        self._addArrayProperty('skills', Array())
        return
