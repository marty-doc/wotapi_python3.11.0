# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/AccuracyStackDecorativeCrosshairMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.decorative_crosshairs.vehicle_decorative_crosshair import VehicleDecorativeCrosshair

class AccuracyStackDecorativeCrosshairMeta(VehicleDecorativeCrosshair):

    def as_setInitDataS(self, maxStackCount, speedLimit):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(maxStackCount, speedLimit)
        return

    def as_setStacksProgresS(self, count, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setStacksProgres(count, progress)
        return

    def as_setGainingActiveS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setGainingActive(value)
        return

    def as_setSpeedLimitActiveS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setSpeedLimitActive(value)
        return
