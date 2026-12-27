# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineInGameRankMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class FrontlineInGameRankMeta(BaseDAAPIComponent):

    def levelUpAnimationComplete(self):
        self._printOverrideError('levelUpAnimationComplete')
        return

    def as_triggerLevelUpS(self, previousProgress):
        if self._isDAAPIInited():
            return self.flashObject.as_triggerLevelUp(previousProgress)
        return

    def as_updateProgressS(self, previousProgress, currentProgress):
        if self._isDAAPIInited():
            return self.flashObject.as_updateProgress(previousProgress, currentProgress)
        return

    def as_setRankS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setRank(data)
        return
