# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/DeathCamHudMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class DeathCamHudMeta(BaseDAAPIComponent):

    def onAnimationFinished(self):
        self._printOverrideError('onAnimationFinished')
        return

    def as_setTextsS(self, cameraText, skipText):
        if self._isDAAPIInited():
            return self.flashObject.as_setTexts(cameraText, skipText)
        return

    def as_showBarsS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_showBars()
        return

    def as_hideBarsS(self, isActive):
        if self._isDAAPIInited():
            return self.flashObject.as_hideBars(isActive)
        return
