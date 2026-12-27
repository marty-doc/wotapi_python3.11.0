# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/skill_training_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model import SkillExtendedModel

class SkillTrainingModel(SkillExtendedModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(SkillTrainingModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsSelected(self):
        return self._getBool(9)

    def setIsSelected(self, value):
        self._setBool(9, value)
        return

    def getIsLearned(self):
        return self._getBool(10)

    def setIsLearned(self, value):
        self._setBool(10, value)
        return

    def getPopularityList(self):
        return self._getArray(11)

    def setPopularityList(self, value):
        self._setArray(11, value)
        return

    @staticmethod
    def getPopularityListType():
        return int

    def _initialize(self):
        super(SkillTrainingModel, self)._initialize()
        self._addBoolProperty('isSelected', False)
        self._addBoolProperty('isLearned', False)
        self._addArrayProperty('popularityList', Array())
        return
