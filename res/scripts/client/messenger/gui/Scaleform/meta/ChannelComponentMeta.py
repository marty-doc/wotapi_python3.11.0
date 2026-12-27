# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class ChannelComponentMeta(BaseDAAPIComponent):

    def isJoined(self):
        self._printOverrideError('isJoined')
        return

    def sendMessage(self, message):
        self._printOverrideError('sendMessage')
        return

    def getHistory(self):
        self._printOverrideError('getHistory')
        return

    def getMessageMaxLength(self):
        self._printOverrideError('getMessageMaxLength')
        return

    def onLinkClick(self, linkCode):
        self._printOverrideError('onLinkClick')
        return

    def as_notifyInfoChangedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_notifyInfoChanged()
        return

    def as_setJoinedS(self, flag):
        if self._isDAAPIInited():
            return self.flashObject.as_setJoined(flag)
        return

    def as_addMessageS(self, message):
        if self._isDAAPIInited():
            return self.flashObject.as_addMessage(message)
        return

    def as_getLastUnsentMessageS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_getLastUnsentMessage()
        return

    def as_setLastUnsentMessageS(self, message):
        if self._isDAAPIInited():
            return self.flashObject.as_setLastUnsentMessage(message)
        return
