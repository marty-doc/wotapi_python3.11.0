# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BrowserScreenMeta.py
from gui.Scaleform.framework.entities.View import View

class BrowserScreenMeta(View):

    def onCloseBtnClick(self):
        self._printOverrideError('onCloseBtnClick')
        return

    def onEscapePress(self):
        self._printOverrideError('onEscapePress')
        return

    def onFocusChange(self, hasFocus):
        self._printOverrideError('onFocusChange')
        return

    def viewSize(self, width, height):
        self._printOverrideError('viewSize')
        return

    def as_loadBrowserS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_loadBrowser()
        return

    def as_setBrowserParamsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setBrowserParams(data)
        return
