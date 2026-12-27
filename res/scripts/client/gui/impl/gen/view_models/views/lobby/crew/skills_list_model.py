# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/skills_list_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.crew.components.component_base_model import ComponentBaseModel
from gui.impl.gen.view_models.views.lobby.crew.skill_training_model import SkillTrainingModel

class SkillsListModel(ComponentBaseModel):
    __slots__ = ('onSkillClick', 'onSkillHover', 'onSkillOut', 'onTrain', 'onCancel')

    def __init__(self, properties=4, commands=5):
        super(SkillsListModel, self).__init__(properties=properties, commands=commands)
        return

    def getIrrelevantSkillsList(self):
        return self._getArray(1)

    def setIrrelevantSkillsList(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getIrrelevantSkillsListType():
        return SkillTrainingModel

    def getCommonSkillsList(self):
        return self._getArray(2)

    def setCommonSkillsList(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getCommonSkillsListType():
        return SkillTrainingModel

    def getRegularSkillsList(self):
        return self._getArray(3)

    def setRegularSkillsList(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getRegularSkillsListType():
        return SkillTrainingModel

    def _initialize(self):
        super(SkillsListModel, self)._initialize()
        self._addArrayProperty('irrelevantSkillsList', Array())
        self._addArrayProperty('commonSkillsList', Array())
        self._addArrayProperty('regularSkillsList', Array())
        self.onSkillClick = self._addCommand('onSkillClick')
        self.onSkillHover = self._addCommand('onSkillHover')
        self.onSkillOut = self._addCommand('onSkillOut')
        self.onTrain = self._addCommand('onTrain')
        self.onCancel = self._addCommand('onCancel')
        return
