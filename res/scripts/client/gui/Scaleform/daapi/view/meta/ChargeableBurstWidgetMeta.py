# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ChargeableBurstWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class ChargeableBurstWidgetMeta(VehicleMechanicWidget):

    def as_setupS(self, penetrationCount, burstShootCount):
        if self._isDAAPIInited():
            return self.flashObject.as_setup(penetrationCount, burstShootCount)
        return

    def as_setModeS(self, isBurstMode, isInstantly):
        if self._isDAAPIInited():
            return self.flashObject.as_setMode(isBurstMode, isInstantly)
        return

    def as_setChargesS(self, charges, burstShotCount, isInstantly):
        if self._isDAAPIInited():
            return self.flashObject.as_setCharges(charges, burstShotCount, isInstantly)
        return

    def as_setShellsQuantityLeftS(self, count):
        if self._isDAAPIInited():
            return self.flashObject.as_setShellsQuantityLeft(count)
        return

    def as_updateBurstReloadingStateS(self, isReloading):
        if self._isDAAPIInited():
            return self.flashObject.as_updateBurstReloadingState(isReloading)
        return
