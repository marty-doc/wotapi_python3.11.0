# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BustleFeedWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class BustleFeedWidgetMeta(VehicleMechanicWidget):

    def as_setProgressS(self, progress, time):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(progress, time)
        return

    def as_setLockS(self, isLocked):
        if self._isDAAPIInited():
            return self.flashObject.as_setLock(isLocked)
        return

    def as_setAvailabilityS(self, isDisable):
        if self._isDAAPIInited():
            return self.flashObject.as_setAvailability(isDisable)
        return

    def as_setCommandS(self, command):
        if self._isDAAPIInited():
            return self.flashObject.as_setCommand(command)
        return
