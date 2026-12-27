# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/DecorativeCrosshairPanelMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.panels_common import VehicleMechanicsPanel

class DecorativeCrosshairPanelMeta(VehicleMechanicsPanel):

    def as_addDecorCrosshairS(self, type):
        if self._isDAAPIInited():
            return self.flashObject.as_addDecorCrosshair(type)
        return

    def as_setVisibleS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setVisible(value)
        return

    def as_updateLayoutS(self, x, y):
        if self._isDAAPIInited():
            return self.flashObject.as_updateLayout(x, y)
        return

    def as_updateCrosshairTypeS(self, type):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCrosshairType(type)
        return
