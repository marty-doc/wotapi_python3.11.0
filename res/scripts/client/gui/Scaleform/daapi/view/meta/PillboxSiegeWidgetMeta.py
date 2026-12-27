# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PillboxSiegeWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class PillboxSiegeWidgetMeta(VehicleMechanicWidget):

    def as_setProgressS(self, progress, timeLeft):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(progress, timeLeft)
        return

    def as_setConditionS(self, condition, isUpdatable):
        if self._isDAAPIInited():
            return self.flashObject.as_setCondition(condition, isUpdatable)
        return

    def as_setDeviceStatesS(self, deviceStates):
        if self._isDAAPIInited():
            return self.flashObject.as_setDeviceStates(deviceStates)
        return

    def as_setCommandS(self, command, affectOn, duration):
        if self._isDAAPIInited():
            return self.flashObject.as_setCommand(command, affectOn, duration)
        return
