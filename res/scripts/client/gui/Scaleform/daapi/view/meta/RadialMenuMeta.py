# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RadialMenuMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class RadialMenuMeta(BaseDAAPIComponent):

    def onSelect(self):
        self._printOverrideError('onSelect')
        return

    def onAction(self, action):
        self._printOverrideError('onAction')
        return

    def onHideCompleted(self):
        self._printOverrideError('onHideCompleted')
        return

    def onRefresh(self):
        self._printOverrideError('onRefresh')
        return

    def as_buildDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_buildData(data)
        return

    def as_showS(self, cursorX, cursorY, radialState, staticShortcutsDiff, replyStateDiff, offset):
        if self._isDAAPIInited():
            return self.flashObject.as_show(cursorX, cursorY, radialState, staticShortcutsDiff, replyStateDiff, offset)
        return

    def as_hideS(self, allowAction):
        if self._isDAAPIInited():
            return self.flashObject.as_hide(allowAction)
        return
