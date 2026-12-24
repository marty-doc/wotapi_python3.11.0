# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/tank_setup/tooltips/deconstruct_from_vehicle_tooltip.py
from frameworks.wulf import ViewSettings
from gui.impl.gen.view_models.views.lobby.tank_setup.tooltips.deconstruct_from_vehicle_tooltip_model import DeconstructFromVehicleTooltipModel
from gui.impl.pub import ViewImpl
from gui.impl.gen import R

class DeconstructFromVehicleTooltip(ViewImpl):
    __slots__ = ('equipmentName', 'vehicleNames')

    def __init__(self, equipmentName, vehicleNames, layoutID=R.views.lobby.tanksetup.tooltips.DeconstructFromVehicleTooltip()):
        settings = ViewSettings(layoutID)
        settings.model = DeconstructFromVehicleTooltipModel()
        self.equipmentName = equipmentName
        self.vehicleNames = vehicleNames
        super(DeconstructFromVehicleTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(DeconstructFromVehicleTooltip, self).getViewModel()

    def _initialize(self, *args, **kwargs):
        super(DeconstructFromVehicleTooltip, self)._initialize(*args, **kwargs)
        with self.viewModel.transaction() as model:
            vehicleNames = model.getVehicleNames()
            vehicleNames.clear()
            for vehicle in self.vehicleNames:
                vehicleNames.addString(vehicle)

            vehicleNames.invalidate()
            model.setEquipmentName(self.equipmentName)
        return
