# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionsPageMeta.py
from gui.Scaleform.framework.entities.View import View

class PersonalMissionsPageMeta(View):

    def onBarClick(self, chainID, operationIdx):
        self._printOverrideError('onBarClick')
        return

    def onSkipTaskClick(self, btnID):
        self._printOverrideError('onSkipTaskClick')
        return

    def onBackBtnClick(self):
        self._printOverrideError('onBackBtnClick')
        return

    def closeView(self):
        self._printOverrideError('closeView')
        return

    def onTutorialAcceptBtnClicked(self):
        self._printOverrideError('onTutorialAcceptBtnClicked')
        return

    def showAwards(self):
        self._printOverrideError('showAwards')
        return

    def as_setContentVisibleS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setContentVisible(value)
        return

    def as_initViewS(self, pmType, chainsLen):
        if self._isDAAPIInited():
            return self.flashObject.as_initView(pmType, chainsLen)
        return

    def as_reInitViewS(self, pmType, chainsLen):
        if self._isDAAPIInited():
            return self.flashObject.as_reInitView(pmType, chainsLen)
        return

    def as_setHeaderDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setHeaderData(data)
        return

    def as_updateSideBarDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateSideBarData(data)
        return

    def as_setStatusDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setStatusData(data)
        return

    def as_setSelectedBranchIndexS(self, index):
        if self._isDAAPIInited():
            return self.flashObject.as_setSelectedBranchIndex(index)
        return

    def as_showFirstAwardSheetObtainedPopupS(self, useAnim, data):
        if self._isDAAPIInited():
            return self.flashObject.as_showFirstAwardSheetObtainedPopup(useAnim, data)
        return

    def as_showFourAwardSheetsObtainedPopupS(self, useAnim, data):
        if self._isDAAPIInited():
            return self.flashObject.as_showFourAwardSheetsObtainedPopup(useAnim, data)
        return

    def as_hideAwardSheetObtainedPopupS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hideAwardSheetObtainedPopup()
        return

    def as_showAwardsPopoverForTutorS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_showAwardsPopoverForTutor()
        return
