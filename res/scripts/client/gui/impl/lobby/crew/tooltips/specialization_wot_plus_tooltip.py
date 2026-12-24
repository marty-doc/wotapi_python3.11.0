# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/tooltips/specialization_wot_plus_tooltip.py
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.crew.tooltips.specialization_wot_plus_tooltip_model import SpecializationWotPlusTooltipModel
from gui.impl.pub import ViewImpl
from helpers import dependency
from skeletons.gui.shared import IItemsCache

class SpecializationWotPlusTooltip(ViewImpl):
    __slots__ = ('vehicleCD', )
    _itemsCache = dependency.descriptor(IItemsCache)

    def __init__(self, vehicleCD, layoutID=R.views.lobby.crew.tooltips.SpecializationWotPlusTooltip()):
        settings = ViewSettings(layoutID)
        settings.model = SpecializationWotPlusTooltipModel()
        super(SpecializationWotPlusTooltip, self).__init__(settings)
        self.vehicleCD = vehicleCD
        return

    @property
    def viewModel(self):
        return super(SpecializationWotPlusTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(SpecializationWotPlusTooltip, self)._onLoading()
        vehicle = self._itemsCache.items.getItemByCD(self.vehicleCD)
        with self.viewModel.transaction() as model:
            model.vehicle.setVehicleLvl(vehicle.level)
            model.vehicle.setVehicleType(vehicle.type)
            model.vehicle.setVehicleName(vehicle.userName)
        return
