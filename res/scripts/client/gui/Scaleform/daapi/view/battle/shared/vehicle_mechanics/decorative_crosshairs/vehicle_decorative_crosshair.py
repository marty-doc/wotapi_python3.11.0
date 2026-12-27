# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/vehicle_mechanics/decorative_crosshairs/vehicle_decorative_crosshair.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.BaseDecorativeCrosshairMeta import BaseDecorativeCrosshairMeta
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater import IMechanicPassengerView

class VehicleDecorativeCrosshair(BaseDecorativeCrosshairMeta, IMechanicPassengerView):

    def setVisibleForPassenger(self, visibleForPassenger):
        self.as_setVisibleS(visibleForPassenger)
        return
