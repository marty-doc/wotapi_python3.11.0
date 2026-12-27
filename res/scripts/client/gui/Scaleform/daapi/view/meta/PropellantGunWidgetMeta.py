# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PropellantGunWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class PropellantGunWidgetMeta(VehicleMechanicWidget):

    def as_setChargeValuesS(self, chargeProgress, chargeDamage):
        if self._isDAAPIInited():
            return self.flashObject.as_setChargeValues(chargeProgress, chargeDamage)
        return

    def as_setupThresholdS(self, chargeThreshold):
        if self._isDAAPIInited():
            return self.flashObject.as_setupThreshold(chargeThreshold)
        return

    def as_showHotKeysS(self, isShow=True):
        if self._isDAAPIInited():
            return self.flashObject.as_showHotKeys(isShow)
        return

    def as_activateHotKeyS(self, command):
        if self._isDAAPIInited():
            return self.flashObject.as_activateHotKey(command)
        return
