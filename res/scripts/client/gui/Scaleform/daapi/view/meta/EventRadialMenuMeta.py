# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/EventRadialMenuMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class EventRadialMenuMeta(BaseDAAPIComponent):

    def showHandCursor(self):
        self._printOverrideError('showHandCursor')
        return

    def hideHandCursor(self):
        self._printOverrideError('hideHandCursor')
        return

    def leaveRadialMode(self):
        self._printOverrideError('leaveRadialMode')
        return

    def as_showWithNameS(self, radialState, offset, ratio, targetDisplayName):
        if self._isDAAPIInited():
            return self.flashObject.as_showWithName(radialState, offset, ratio, targetDisplayName)
        return
