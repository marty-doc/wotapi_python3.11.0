# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/discount_vehicle_card_tooltip_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.discount_vehicle_card import DiscountVehicleCard

class DiscountVehicleCardTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(DiscountVehicleCardTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehicleName(self):
        return self._getString(0)

    def setVehicleName(self, value):
        self._setString(0, value)
        return

    def getVehiclesList(self):
        return self._getArray(1)

    def setVehiclesList(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getVehiclesListType():
        return DiscountVehicleCard

    def _initialize(self):
        super(DiscountVehicleCardTooltipModel, self)._initialize()
        self._addStringProperty('vehicleName', '')
        self._addArrayProperty('vehiclesList', Array())
        return
