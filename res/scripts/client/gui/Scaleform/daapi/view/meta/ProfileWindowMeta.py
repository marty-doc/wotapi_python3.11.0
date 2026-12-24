# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ProfileWindowMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class ProfileWindowMeta(AbstractWindowView):

    def userAddFriend(self):
        self._printOverrideError('userAddFriend')
        return

    def userAddToClan(self):
        self._printOverrideError('userAddToClan')
        return

    def userSetIgnored(self):
        self._printOverrideError('userSetIgnored')
        return

    def userCreatePrivateChannel(self):
        self._printOverrideError('userCreatePrivateChannel')
        return

    def as_setInitDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(data)
        return

    def as_addFriendAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_addFriendAvailable(value)
        return

    def as_addToClanAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_addToClanAvailable(value)
        return

    def as_addToClanVisibleS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_addToClanVisible(value)
        return

    def as_setIgnoredAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setIgnoredAvailable(value)
        return

    def as_setCreateChannelAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCreateChannelAvailable(value)
        return
