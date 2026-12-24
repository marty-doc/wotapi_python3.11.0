# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class ILSVehicleSelectionController(IGameController):

    def activate(self):
        raise NotImplementedError
        return

    def deactivate(self):
        raise NotImplementedError
        return

    def selectModeVehicle(self, vehInvID=0):
        raise NotImplementedError
        return

    def selectVehicle(self, vehInvID):
        raise NotImplementedError
        return
