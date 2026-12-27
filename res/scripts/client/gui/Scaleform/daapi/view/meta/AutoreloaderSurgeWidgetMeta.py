# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/AutoreloaderSurgeWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class AutoreloaderSurgeWidgetMeta(VehicleMechanicWidget):

    def as_setStagesProgressS(self, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setStagesProgress(progress)
        return

    def as_setAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setAvailable(value)
        return

    def as_setChargeCountS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setChargeCount(value)
        return

    def as_setSectorCountS(self, count):
        if self._isDAAPIInited():
            return self.flashObject.as_setSectorCount(count)
        return

    def as_setBoostedChargeS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setBoostedCharge(value)
        return
