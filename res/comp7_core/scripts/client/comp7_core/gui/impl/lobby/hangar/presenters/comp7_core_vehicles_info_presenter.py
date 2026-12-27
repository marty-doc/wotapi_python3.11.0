# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/impl/lobby/hangar/presenters/comp7_core_vehicles_info_presenter.py
from __future__ import absolute_import
import typing
from gui.impl.lobby.common.presenters.vehicles_info_presenter import VehiclesInfoPresenter
if typing.TYPE_CHECKING:
    from gui.shared.gui_items import Vehicle

class Comp7CoreVehiclesInfoPresenter(VehiclesInfoPresenter):

    @property
    def _modeController(self):
        return NotImplementedError

    def _toModelItem(self, vehicle):
        modelItem = super(Comp7CoreVehiclesInfoPresenter, self)._toModelItem(vehicle)
        modelItem['isSuitableVehicle'] = self._modeController.isSuitableVehicle(vehicle) is None
        return modelItem
