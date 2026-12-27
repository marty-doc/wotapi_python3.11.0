# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BrowserViewStackExPaddingMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BrowserViewStackExPaddingMeta(BaseDAAPIComponent):

    def setViewSize(self, width, height):
        self._printOverrideError('setViewSize')
        return

    def as_setAllowWaitingS(self, value, startImmediately):
        if self._isDAAPIInited():
            return self.flashObject.as_setAllowWaiting(value, startImmediately)
        return

    def as_setWaitingMessageS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setWaitingMessage(value)
        return

    def as_createBrowserViewS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_createBrowserView()
        return
