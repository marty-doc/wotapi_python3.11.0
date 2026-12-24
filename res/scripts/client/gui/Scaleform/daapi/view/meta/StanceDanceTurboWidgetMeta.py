# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StanceDanceTurboWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class StanceDanceTurboWidgetMeta(VehicleMechanicWidget):

    def as_setProgressS(self, isSwitchingState, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(isSwitchingState, progress)
        return

    def as_setSpeedS(self, currentSpeed, isActive):
        if self._isDAAPIInited():
            return self.flashObject.as_setSpeed(currentSpeed, isActive)
        return

    def as_setParamsS(self, maxSpeed, maxActiveSpeed, maxTurboSpeed, gainSpeed):
        if self._isDAAPIInited():
            return self.flashObject.as_setParams(maxSpeed, maxActiveSpeed, maxTurboSpeed, gainSpeed)
        return

    def as_switchTimerS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_switchTimer(value)
        return

    def as_keysVisibleS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_keysVisible(value)
        return
