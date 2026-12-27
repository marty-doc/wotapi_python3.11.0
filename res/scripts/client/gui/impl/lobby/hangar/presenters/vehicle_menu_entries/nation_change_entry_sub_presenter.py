# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/nation_change_entry_sub_presenter.py
from __future__ import absolute_import
from CurrentVehicle import g_currentVehicle
from gui.impl.gen.view_models.views.lobby.hangar.vehicle_menu_model import VehicleMenuModel
from gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter import BaseMenuEntrySubPresenter
from gui.prb_control.entities.base.listener import IPrbListener
from gui.shared import events, EVENT_BUS_SCOPE
from gui.shared.event_dispatcher import showChangeVehicleNationDialog

class NationChangeEntrySubPresenter(BaseMenuEntrySubPresenter, IPrbListener):

    def onNavigate(self):
        showChangeVehicleNationDialog(g_currentVehicle.item.intCD)
        return

    def _getListeners(self):
        return (
         (
          events.PrebattleEvent.SWITCHED, self.__onPrbEntitySwitched, EVENT_BUS_SCOPE.LOBBY),)

    def _getEvents(self):
        return (
         (
          self._cameraController.onEnabledChange, self.__onCameraEnabledChange),)

    def _getState(self):
        if g_currentVehicle.isPresent() and g_currentVehicle.item.isNationChangeAvailable:
            return VehicleMenuModel.ENABLED
        if g_currentVehicle.item.hasNationGroup:
            return VehicleMenuModel.DISABLED
        return VehicleMenuModel.UNAVAILABLE

    def __onPrbEntitySwitched(self, _):
        self.packEntry()
        return

    def __onCameraEnabledChange(self, _):
        self.packEntry()
        return
