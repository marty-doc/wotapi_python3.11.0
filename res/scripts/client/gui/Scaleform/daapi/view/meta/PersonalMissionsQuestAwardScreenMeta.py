# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionsQuestAwardScreenMeta.py
from gui.Scaleform.framework.entities.View import View

class PersonalMissionsQuestAwardScreenMeta(View):

    def closeView(self):
        self._printOverrideError('closeView')
        return

    def onNextQuestLinkClick(self):
        self._printOverrideError('onNextQuestLinkClick')
        return

    def onNextQuestBtnClick(self):
        self._printOverrideError('onNextQuestBtnClick')
        return

    def onRecruitBtnClick(self):
        self._printOverrideError('onRecruitBtnClick')
        return

    def onContinueBtnClick(self):
        self._printOverrideError('onContinueBtnClick')
        return

    def onOkBtnClick(self):
        self._printOverrideError('onOkBtnClick')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return
