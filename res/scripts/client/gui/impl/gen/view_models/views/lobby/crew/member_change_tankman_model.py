# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/member_change_tankman_model.py
from gui.impl.gen.view_models.views.lobby.crew.tankman_model import TankmanModel

class MemberChangeTankmanModel(TankmanModel):
    __slots__ = ()

    def __init__(self, properties=24, commands=0):
        super(MemberChangeTankmanModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsInSameVehicle(self):
        return self._getBool(23)

    def setIsInSameVehicle(self, value):
        self._setBool(23, value)
        return

    def _initialize(self):
        super(MemberChangeTankmanModel, self)._initialize()
        self._addBoolProperty('isInSameVehicle', False)
        return
