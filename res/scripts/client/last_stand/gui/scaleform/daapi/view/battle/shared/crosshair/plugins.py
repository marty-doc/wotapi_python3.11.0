# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/shared/crosshair/plugins.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.crosshair.plugins import VehicleStatePlugin
from last_stand.gui.battle_control.ls_battle_constants import VEHICLE_VIEW_STATE

class LSVehicleStatePlugin(VehicleStatePlugin):

    def _onVehicleStateUpdated(self, state, value):
        if state == VEHICLE_VIEW_STATE.LS_MAX_HEALTH:
            self._setMaxHealth(value)
        super(LSVehicleStatePlugin, self)._onVehicleStateUpdated(state, value)
        return
