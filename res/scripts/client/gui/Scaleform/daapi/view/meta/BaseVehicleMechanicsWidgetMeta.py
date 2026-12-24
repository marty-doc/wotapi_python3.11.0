# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BaseVehicleMechanicsWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.components_common import VehicleMechanicDAAPIComponent

class BaseVehicleMechanicsWidgetMeta(VehicleMechanicDAAPIComponent):

    def as_setStateS(self, state, isInstantly=False):
        if self._isDAAPIInited():
            return self.flashObject.as_setState(state, isInstantly)
        return

    def as_setHotKeysS(self, keyCodes):
        if self._isDAAPIInited():
            return self.flashObject.as_setHotKeys(keyCodes)
        return

    def as_setVisibleS(self, visible):
        if self._isDAAPIInited():
            return self.flashObject.as_setVisible(visible)
        return

    def as_setCrosshairTypeS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCrosshairType(value)
        return

    def as_setTimeS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_setTime(time)
        return
