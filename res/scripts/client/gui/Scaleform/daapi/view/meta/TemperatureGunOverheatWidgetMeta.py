# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/TemperatureGunOverheatWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class TemperatureGunOverheatWidgetMeta(VehicleMechanicWidget):

    def as_setupThresholdsS(self, warning, overheat):
        if self._isDAAPIInited():
            return self.flashObject.as_setupThresholds(warning, overheat)
        return

    def as_setTemperatureS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setTemperature(value)
        return
