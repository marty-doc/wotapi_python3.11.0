# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/LowChargeShotWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class LowChargeShotWidgetMeta(VehicleMechanicWidget):

    def as_setInitialTimeS(self, baseTime, lowChargeTime, almostFinishedTime, lowChargeCap, shellChangeTime):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitialTime(baseTime, lowChargeTime, almostFinishedTime, lowChargeCap, shellChangeTime)
        return

    def as_setTimeLeftS(self, timeLeft, state, isReplay):
        if self._isDAAPIInited():
            return self.flashObject.as_setTimeLeft(timeLeft, state, isReplay)
        return
