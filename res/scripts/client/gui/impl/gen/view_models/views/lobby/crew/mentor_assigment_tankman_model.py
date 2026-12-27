# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/mentor_assigment_tankman_model.py
from gui.impl.gen.view_models.views.lobby.crew.tankman_model import TankmanModel

class MentorAssigmentTankmanModel(TankmanModel):
    __slots__ = ()

    def __init__(self, properties=25, commands=0):
        super(MentorAssigmentTankmanModel, self).__init__(properties=properties, commands=commands)
        return

    def getTotalXP(self):
        return self._getNumber(23)

    def setTotalXP(self, value):
        self._setNumber(23, value)
        return

    def getLostXP(self):
        return self._getNumber(24)

    def setLostXP(self, value):
        self._setNumber(24, value)
        return

    def _initialize(self):
        super(MentorAssigmentTankmanModel, self)._initialize()
        self._addNumberProperty('totalXP', 0)
        self._addNumberProperty('lostXP', 0)
        return
