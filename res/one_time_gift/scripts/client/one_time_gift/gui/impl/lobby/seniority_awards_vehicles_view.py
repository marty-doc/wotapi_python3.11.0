# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py
from __future__ import absolute_import
from gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view import SeniorityRewardVehiclesView
from helpers import dependency
from one_time_gift.gui.shared.lock_overlays import NotificationsLockedView
from one_time_gift.skeletons.gui.game_control import IOneTimeGiftController

class OTGSeniorityRewardVehiclesView(NotificationsLockedView, SeniorityRewardVehiclesView):
    __otgCtrl = dependency.descriptor(IOneTimeGiftController)

    def _getIsOtgRewardsAvailable(self):
        return self.__otgCtrl.isEntryPointEnabled

    def _getEvents(self):
        return super(OTGSeniorityRewardVehiclesView, self)._getEvents() + (
         (
          self.__otgCtrl.onSettingsChanged, self._onSettingsChange),
         (
          self.__otgCtrl.onEntryPointUpdated, self._onSettingsChange),
         (
          self.__otgCtrl.onPlayerOTGStatusChanged, self._onSettingsChange))

    def _onSettingsChange(self):
        with self.viewModel.transaction() as vm:
            vm.setIsOtgRewardsAvailable(self._getIsOtgRewardsAvailable())
        return
