# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicles_statistics_presenter.py
from __future__ import absolute_import
import typing
from gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter import VehiclesStatisticsPresenter
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

class FLVehiclesStatisticsPresenter(VehiclesStatisticsPresenter):

    def _getDailyXPFactor(self, vehicle):
        return -1

    def _getMaxBpScore(self, vehicle):
        return (0, 0)
