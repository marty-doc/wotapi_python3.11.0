# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/battle/comp7_vehicle_model.py
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class Comp7VehicleModel(VehicleModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(Comp7VehicleModel, self).__init__(properties=properties, commands=commands)
        return

    def getRoleSkill(self):
        return self._getString(10)

    def setRoleSkill(self, value):
        self._setString(10, value)
        return

    def getOriginalVehicleCD(self):
        return self._getNumber(11)

    def setOriginalVehicleCD(self, value):
        self._setNumber(11, value)
        return

    def _initialize(self):
        super(Comp7VehicleModel, self)._initialize()
        self._addStringProperty('roleSkill', '')
        self._addNumberProperty('originalVehicleCD', 0)
        return
