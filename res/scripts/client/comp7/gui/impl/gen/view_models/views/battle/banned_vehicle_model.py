# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/battle/banned_vehicle_model.py
from comp7.gui.impl.gen.view_models.views.battle.comp7_vehicle_model import Comp7VehicleModel

class BannedVehicleModel(Comp7VehicleModel):
    __slots__ = ()

    def __init__(self, properties=13, commands=0):
        super(BannedVehicleModel, self).__init__(properties=properties, commands=commands)
        return

    def getCount(self):
        return self._getNumber(12)

    def setCount(self, value):
        self._setNumber(12, value)
        return

    def _initialize(self):
        super(BannedVehicleModel, self)._initialize()
        self._addNumberProperty('count', 0)
        return
