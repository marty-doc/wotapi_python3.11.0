# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tanksetup/tooltips/popular_loadouts_tooltip_model.py
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class PopularLoadoutsTooltipModel(VehicleModel):
    __slots__ = ()

    def __init__(self, properties=11, commands=0):
        super(PopularLoadoutsTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getOptionalDevicesResultType(self):
        return self._getNumber(10)

    def setOptionalDevicesResultType(self, value):
        self._setNumber(10, value)
        return

    def _initialize(self):
        super(PopularLoadoutsTooltipModel, self)._initialize()
        self._addNumberProperty('optionalDevicesResultType', 0)
        return
