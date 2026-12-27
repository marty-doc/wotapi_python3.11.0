# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/vehicle_view_states.py
from __future__ import absolute_import
from fun_random.gui.feature.util.fun_mixins import FunSubModesWatcher
from fun_random.gui.feature.util.fun_wrappers import hasDesiredSubMode
from gui.vehicle_view_states import SelectedViewState

class FunRandomVehicleViewState(SelectedViewState, FunSubModesWatcher):

    @classmethod
    def isSuitableVehicle(cls, vehicle):
        return cls._funRandomCtrl.isOnlyFunRandomVehicle(vehicle.item)

    def setCustomizationVisible(self, customizationVisible):
        self._isCustomizationVisible = customizationVisible
        return

    def setEliteShown(self, eliteShown):
        self._isEliteShown = eliteShown
        return

    def setLevelShown(self, levelShown):
        self._isLevelShown = levelShown
        return

    def setMaintenanceVisible(self, maintenanceVisible):
        self._isMaintenanceVisible = maintenanceVisible
        return

    def setRoleShown(self, roleShown):
        self._isRoleShown = roleShown
        return

    def _resolveVehicleState(self, vehicle):
        super(FunRandomVehicleViewState, self)._resolveVehicleState(vehicle)
        self.__resolveStateByCurrentSubMode(vehicle)
        return

    @hasDesiredSubMode()
    def __resolveStateByCurrentSubMode(self, vehicle):
        self.getDesiredSubMode().resolveVehicleViewState(self, vehicle)
        return
