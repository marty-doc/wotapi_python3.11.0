# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py
from gui.impl.gen.view_models.views.lobby.crew.dialogs.dialog_tankman_base_model import DialogTankmanBaseModel

class DialogTankmanModel(DialogTankmanBaseModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(DialogTankmanModel, self).__init__(properties=properties, commands=commands)
        return

    def getSkillEfficiency(self):
        return self._getReal(6)

    def setSkillEfficiency(self, value):
        self._setReal(6, value)
        return

    def getPrevSkillEfficiency(self):
        return self._getReal(7)

    def setPrevSkillEfficiency(self, value):
        self._setReal(7, value)
        return

    def getFullSkillsCount(self):
        return self._getNumber(8)

    def setFullSkillsCount(self, value):
        self._setNumber(8, value)
        return

    def _initialize(self):
        super(DialogTankmanModel, self)._initialize()
        self._addRealProperty('skillEfficiency', 0.0)
        self._addRealProperty('prevSkillEfficiency', 0.0)
        self._addNumberProperty('fullSkillsCount', 0)
        return
