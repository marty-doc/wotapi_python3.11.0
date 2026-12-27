# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ChargeShotWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class ChargeShotWidgetMeta(VehicleMechanicWidget):

    def as_setUpdateProgressS(self, stack, progressValue):
        if self._isDAAPIInited():
            return self.flashObject.as_setUpdateProgress(stack, progressValue)
        return

    def as_setShootBlockS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setShootBlock(value)
        return

    def as_setDamageS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setDamage(value)
        return

    def as_showShootBlockAnimationS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_showShootBlockAnimation()
        return
