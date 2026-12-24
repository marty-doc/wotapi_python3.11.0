# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/lobby/mission_tooltip.py
from __future__ import absolute_import
import typing
from debug_utils import LOG_ERROR
from frameworks.wulf.view.view import ViewSettings
from gui.impl.gen import R
from story_mode.gui.impl.gen.view_models.views.lobby.mission_selection_tooltip_model import MissionSelectionTooltipModel
from gui.impl.pub import ViewImpl
if typing.TYPE_CHECKING:
    from gui.shared.gui_items import Vehicle

class MissionTooltip(ViewImpl):

    def __init__(self, vehicle):
        settings = ViewSettings(R.views.story_mode.mono.lobby.tooltips.mission_tooltip(), model=MissionSelectionTooltipModel())
        super(MissionTooltip, self).__init__(settings)
        self._vehicle = vehicle
        return

    @property
    def viewModel(self):
        return super(MissionTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(MissionTooltip, self)._onLoading(*args, **kwargs)
        self.viewModel.setVehicleName(self._vehicle.userName)
        self.viewModel.setVehicleDescription(self._vehicle.fullDescription)
        vehicleName = self._vehicle.name.split(':', 1)[-1].lower()
        iconRes = R.images.story_mode.gui.maps.icons.missionSelection.tooltip.vehicle.dyn(vehicleName)
        if iconRes.exists():
            self.viewModel.setVehicleIcon(iconRes())
        else:
            LOG_ERROR('Tooltip icon not found for vehicle %s.' % vehicleName)
        return

    def _finalize(self):
        super(MissionTooltip, self)._finalize()
        self._vehicle = None
        return
