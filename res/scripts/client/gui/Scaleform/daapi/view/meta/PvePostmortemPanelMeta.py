# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PvePostmortemPanelMeta.py
from gui.Scaleform.daapi.view.battle.shared.postmortem_panel import PostmortemPanel

class PvePostmortemPanelMeta(PostmortemPanel):

    def updateTime(self, value):
        self._printOverrideError('updateTime')
        return

    def as_setHintTitleS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setHintTitle(value)
        return

    def as_setHintDescrS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setHintDescr(value)
        return

    def as_setTimerS(self, totalTime, currentTime):
        if self._isDAAPIInited():
            return self.flashObject.as_setTimer(totalTime, currentTime)
        return

    def as_setCanExitS(self, canExit):
        if self._isDAAPIInited():
            return self.flashObject.as_setCanExit(canExit)
        return

    def as_showLockedLivesS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_showLockedLives()
        return

    def as_hidePanelS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hidePanel()
        return
