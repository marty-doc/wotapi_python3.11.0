# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehiclePreviewBottomPanelShowcaseStyleBuyingMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class VehiclePreviewBottomPanelShowcaseStyleBuyingMeta(BaseDAAPIComponent):

    def onBuyClick(self):
        self._printOverrideError('onBuyClick')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_updateTimeRemainingS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_updateTimeRemaining(value)
        return

    def as_setBuyingTimeElapsedS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setBuyingTimeElapsed(value)
        return
