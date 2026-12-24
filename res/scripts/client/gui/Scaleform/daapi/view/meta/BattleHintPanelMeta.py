# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleHintPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleHintPanelMeta(BaseDAAPIComponent):

    def onPlaySound(self, soundType):
        self._printOverrideError('onPlaySound')
        return

    def onHideComplete(self):
        self._printOverrideError('onHideComplete')
        return

    def as_setDataS(self, hotKey, messageLeft, messageRight, offsetX, offsetY, reducedPanning, centeredMessage=False):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(hotKey, messageLeft, messageRight, offsetX, offsetY, reducedPanning, centeredMessage)
        return

    def as_toggleS(self, isShow):
        if self._isDAAPIInited():
            return self.flashObject.as_toggle(isShow)
        return
