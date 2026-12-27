# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionFirstEntryViewMeta.py
from gui.Scaleform.framework.entities.View import View

class PersonalMissionFirstEntryViewMeta(View):

    def playVideo(self):
        self._printOverrideError('playVideo')
        return

    def backBtnClicked(self):
        self._printOverrideError('backBtnClicked')
        return

    def onViewClose(self, isAcceptBtnClick):
        self._printOverrideError('onViewClose')
        return

    def onCardClick(self, cardID):
        self._printOverrideError('onCardClick')
        return

    def onNextCardClick(self, cardID):
        self._printOverrideError('onNextCardClick')
        return

    def onPrevCardClick(self, cardID):
        self._printOverrideError('onPrevCardClick')
        return

    def as_setInitDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(data)
        return

    def as_setDetailedCardDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setDetailedCardData(data)
        return
