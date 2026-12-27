# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py
from gui.Scaleform.framework.entities.View import View

class GammaWizardViewMeta(View):

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def onApply(self):
        self._printOverrideError('onApply')
        return

    def onChangeGamma(self, value):
        self._printOverrideError('onChangeGamma')
        return

    def onReset(self):
        self._printOverrideError('onReset')
        return

    def updateTexture(self, x, y, size):
        self._printOverrideError('updateTexture')
        return

    def as_initDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_initData(data)
        return
