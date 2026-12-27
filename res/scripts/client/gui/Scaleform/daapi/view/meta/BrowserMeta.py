# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BrowserMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BrowserMeta(BaseDAAPIComponent):

    def browserAction(self, action):
        self._printOverrideError('browserAction')
        return

    def browserMove(self, x, y, z):
        self._printOverrideError('browserMove')
        return

    def browserDown(self, x, y, z):
        self._printOverrideError('browserDown')
        return

    def browserUp(self, x, y, z):
        self._printOverrideError('browserUp')
        return

    def browserFocusOut(self):
        self._printOverrideError('browserFocusOut')
        return

    def onBrowserShow(self, needRefresh):
        self._printOverrideError('onBrowserShow')
        return

    def onBrowserHide(self):
        self._printOverrideError('onBrowserHide')
        return

    def invalidateView(self):
        self._printOverrideError('invalidateView')
        return

    def setBrowserSize(self, width, height, scale):
        self._printOverrideError('setBrowserSize')
        return

    def as_loadBitmapS(self, url):
        if self._isDAAPIInited():
            return self.flashObject.as_loadBitmap(url)
        return

    def as_resizeS(self, width, height):
        if self._isDAAPIInited():
            return self.flashObject.as_resize(width, height)
        return

    def as_loadingStartS(self, showContentUnderWaiting):
        if self._isDAAPIInited():
            return self.flashObject.as_loadingStart(showContentUnderWaiting)
        return

    def as_loadingStopS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_loadingStop()
        return

    def as_showServiceViewS(self, header, description):
        if self._isDAAPIInited():
            return self.flashObject.as_showServiceView(header, description)
        return

    def as_hideServiceViewS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hideServiceView()
        return

    def as_changeTitleS(self, title):
        if self._isDAAPIInited():
            return self.flashObject.as_changeTitle(title)
        return
