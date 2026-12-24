# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/skills_training_confirm_dialog_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.dialogs.dialog_template_view_model import DialogTemplateViewModel
from gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model import SkillModel

class SkillsTrainingConfirmDialogModel(DialogTemplateViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=2):
        super(SkillsTrainingConfirmDialogModel, self).__init__(properties=properties, commands=commands)
        return

    def getSkillsList(self):
        return self._getArray(6)

    def setSkillsList(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getSkillsListType():
        return SkillModel

    def _initialize(self):
        super(SkillsTrainingConfirmDialogModel, self)._initialize()
        self._addArrayProperty('skillsList', Array())
        return
