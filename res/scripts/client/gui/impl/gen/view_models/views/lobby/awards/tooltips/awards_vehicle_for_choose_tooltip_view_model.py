# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/awards/tooltips/awards_vehicle_for_choose_tooltip_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel

class AwardsVehicleForChooseTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(AwardsVehicleForChooseTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehiclesList(self):
        return self._getArray(0)

    def setVehiclesList(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getVehiclesListType():
        return VehicleInfoModel

    def _initialize(self):
        super(AwardsVehicleForChooseTooltipViewModel, self)._initialize()
        self._addArrayProperty('vehiclesList', Array())
        return
