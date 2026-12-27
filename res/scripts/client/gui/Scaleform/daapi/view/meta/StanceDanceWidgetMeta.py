# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StanceDanceWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class StanceDanceWidgetMeta(VehicleMechanicWidget):

    def as_setStatusS(self, isFightState, isTurboState, isActiveFightState, isActiveTurboState):
        if self._isDAAPIInited():
            return self.flashObject.as_setStatus(isFightState, isTurboState, isActiveFightState, isActiveTurboState)
        return

    def as_setProgressS(self, isSwitchingState, progressFight, progressTurbo):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(isSwitchingState, progressFight, progressTurbo)
        return
