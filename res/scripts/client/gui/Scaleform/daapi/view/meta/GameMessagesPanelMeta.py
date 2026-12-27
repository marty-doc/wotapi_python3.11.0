# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/GameMessagesPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class GameMessagesPanelMeta(BaseDAAPIComponent):

    def onMessageStarted(self, type, modificator, id):
        self._printOverrideError('onMessageStarted')
        return

    def onMessagePhaseStarted(self, type, modificator, id):
        self._printOverrideError('onMessagePhaseStarted')
        return

    def onMessageEnded(self, type, id):
        self._printOverrideError('onMessageEnded')
        return

    def onMessageHiding(self, type, id):
        self._printOverrideError('onMessageHiding')
        return

    def as_addMessageS(self, messageVO):
        if self._isDAAPIInited():
            return self.flashObject.as_addMessage(messageVO)
        return

    def as_clearMessagesS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_clearMessages()
        return
