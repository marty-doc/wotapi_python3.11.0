# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionsOperationAwardsScreenMeta.py
from gui.Scaleform.framework.entities.View import View

class PersonalMissionsOperationAwardsScreenMeta(View):

    def onCloseWindow(self):
        self._printOverrideError('onCloseWindow')
        return

    def onPlaySound(self, soundType):
        self._printOverrideError('onPlaySound')
        return

    def as_setInitDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(data)
        return

    def as_setAwardDataS(self, awardData):
        if self._isDAAPIInited():
            return self.flashObject.as_setAwardData(awardData)
        return

    def as_setCloseBtnEnabledS(self, enabled):
        if self._isDAAPIInited():
            return self.flashObject.as_setCloseBtnEnabled(enabled)
        return

    def as_playAwardsAnimationS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_playAwardsAnimation()
        return
