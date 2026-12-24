# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/gui/Scaleform/meta/ChannelsManagementWindowMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class ChannelsManagementWindowMeta(AbstractWindowView):

    def getSearchLimitLabel(self):
        self._printOverrideError('getSearchLimitLabel')
        return

    def searchToken(self, token):
        self._printOverrideError('searchToken')
        return

    def joinToChannel(self, index):
        self._printOverrideError('joinToChannel')
        return

    def createChannel(self, name, usePassword, password, retype):
        self._printOverrideError('createChannel')
        return

    def as_hideChannelNameInputS(self, isHide):
        if self._isDAAPIInited():
            return self.flashObject.as_hideChannelNameInput(isHide)
        return

    def as_freezSearchButtonS(self, isEnable):
        if self._isDAAPIInited():
            return self.flashObject.as_freezSearchButton(isEnable)
        return

    def as_getDataProviderS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_getDataProvider()
        return
