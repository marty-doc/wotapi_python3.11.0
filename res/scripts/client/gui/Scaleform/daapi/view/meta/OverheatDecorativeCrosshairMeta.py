# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/OverheatDecorativeCrosshairMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.decorative_crosshairs.vehicle_decorative_crosshair import VehicleDecorativeCrosshair

class OverheatDecorativeCrosshairMeta(VehicleDecorativeCrosshair):

    def as_setStacksProgresS(self, progress, level):
        if self._isDAAPIInited():
            return self.flashObject.as_setStacksProgres(progress, level)
        return

    def as_setHeatProgresS(self, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setHeatProgres(progress)
        return

    def as_updateStateS(self, state):
        if self._isDAAPIInited():
            return self.flashObject.as_updateState(state)
        return

    def as_setInitDataS(self, speedLimit, maxLevel, heatingTime, coolingTime, isSpeedChanged):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(speedLimit, maxLevel, heatingTime, coolingTime, isSpeedChanged)
        return

    def as_setDamageDataS(self, baseDamage, maxDamage):
        if self._isDAAPIInited():
            return self.flashObject.as_setDamageData(baseDamage, maxDamage)
        return
