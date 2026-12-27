# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesSeasonCompleteViewMeta.py
from gui.Scaleform.daapi.view.meta.WrapperViewMeta import WrapperViewMeta

class RankedBattlesSeasonCompleteViewMeta(WrapperViewMeta):

    def showRating(self):
        self._printOverrideError('showRating')
        return

    def closeView(self):
        self._printOverrideError('closeView')
        return

    def onSoundTrigger(self, soundName):
        self._printOverrideError('onSoundTrigger')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setPlaceS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlace(value)
        return

    def as_setAwardsDataS(self, awardsData):
        if self._isDAAPIInited():
            return self.flashObject.as_setAwardsData(awardsData)
        return
