# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PrebattleTimerBaseMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class PrebattleTimerBaseMeta(BaseDAAPIComponent):

    def as_setTimerS(self, totalTime):
        if self._isDAAPIInited():
            return self.flashObject.as_setTimer(totalTime)
        return

    def as_setMessageS(self, msg):
        if self._isDAAPIInited():
            return self.flashObject.as_setMessage(msg)
        return

    def as_hideAllS(self, useAnim):
        if self._isDAAPIInited():
            return self.flashObject.as_hideAll(useAnim)
        return

    def as_setWinConditionTextS(self, winCondition):
        if self._isDAAPIInited():
            return self.flashObject.as_setWinConditionText(winCondition)
        return

    def as_togglePreBattleHighlightsVisibilityS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_togglePreBattleHighlightsVisibility(isVisible)
        return
