# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleLevelPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleLevelPanelMeta(BaseDAAPIComponent):

    def onPlaySound(self, soundType):
        self._printOverrideError('onPlaySound')
        return

    def as_setLevelS(self, currentLevel, nextLevel, currentExperience, targetExperience):
        if self._isDAAPIInited():
            return self.flashObject.as_setLevel(currentLevel, nextLevel, currentExperience, targetExperience)
        return

    def as_setExperienceS(self, currentExperience, targetExperience, expDiff, percent, playSound):
        if self._isDAAPIInited():
            return self.flashObject.as_setExperience(currentExperience, targetExperience, expDiff, percent, playSound)
        return

    def as_setMaxLevelReachedS(self, levelReached):
        if self._isDAAPIInited():
            return self.flashObject.as_setMaxLevelReached(levelReached)
        return

    def as_resetS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_reset()
        return

    def as_setIsPausedS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setIsPaused(value)
        return

    def as_setAnimationS(self, enable):
        if self._isDAAPIInited():
            return self.flashObject.as_setAnimation(enable)
        return
