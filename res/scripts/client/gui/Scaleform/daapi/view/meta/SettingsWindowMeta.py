# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/SettingsWindowMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class SettingsWindowMeta(AbstractWindowView):

    def applySettings(self, settings, isCloseWnd):
        self._printOverrideError('applySettings')
        return

    def autodetectQuality(self):
        self._printOverrideError('autodetectQuality')
        return

    def startVOIPTest(self, isVoiceTestStarted):
        self._printOverrideError('startVOIPTest')
        return

    def updateCaptureDevices(self):
        self._printOverrideError('updateCaptureDevices')
        return

    def onSettingsChange(self, controlID, controlVal):
        self._printOverrideError('onSettingsChange')
        return

    def altVoicesPreview(self):
        self._printOverrideError('altVoicesPreview')
        return

    def altBulbPreview(self, sampleID):
        self._printOverrideError('altBulbPreview')
        return

    def artyBulbPreview(self, sampleID):
        self._printOverrideError('artyBulbPreview')
        return

    def isSoundModeValid(self):
        self._printOverrideError('isSoundModeValid')
        return

    def showWarningDialog(self, dialogID, settings, isCloseWnd):
        self._printOverrideError('showWarningDialog')
        return

    def onTabSelected(self, tabId):
        self._printOverrideError('onTabSelected')
        return

    def onCounterTargetVisited(self, viewId, subViewId, controlsIDs):
        self._printOverrideError('onCounterTargetVisited')
        return

    def autodetectAcousticType(self):
        self._printOverrideError('autodetectAcousticType')
        return

    def canSelectAcousticType(self, index):
        self._printOverrideError('canSelectAcousticType')
        return

    def openGammaWizard(self, x, y, size):
        self._printOverrideError('openGammaWizard')
        return

    def openColorSettings(self):
        self._printOverrideError('openColorSettings')
        return

    def restartNewbieBattleHints(self):
        self._printOverrideError('restartNewbieBattleHints')
        return

    def autodetectPhysicsSoundQuality(self):
        self._printOverrideError('autodetectPhysicsSoundQuality')
        return

    def canSelectPhysicsSoundQuality(self, optionIdx):
        self._printOverrideError('canSelectPhysicsSoundQuality')
        return

    def as_setDataS(self, settingsData):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(settingsData)
        return

    def as_setCaptureDevicesS(self, captureDeviceIdx, devicesData):
        if self._isDAAPIInited():
            return self.flashObject.as_setCaptureDevices(captureDeviceIdx, devicesData)
        return

    def as_updateVideoSettingsS(self, videoSettings):
        if self._isDAAPIInited():
            return self.flashObject.as_updateVideoSettings(videoSettings)
        return

    def as_confirmWarningDialogS(self, isOk, dialogID):
        if self._isDAAPIInited():
            return self.flashObject.as_confirmWarningDialog(isOk, dialogID)
        return

    def as_showLimitedUISettingS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_showLimitedUISetting(isVisible)
        return

    def as_showPhysicsSoundSettingsS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_showPhysicsSoundSettings(isVisible)
        return

    def as_ConfirmationOfApplicationS(self, isApplied):
        if self._isDAAPIInited():
            return self.flashObject.as_ConfirmationOfApplication(isApplied)
        return

    def as_openTabS(self, tabIndex):
        if self._isDAAPIInited():
            return self.flashObject.as_openTab(tabIndex)
        return

    def as_setGraphicsPresetS(self, presetNum):
        if self._isDAAPIInited():
            return self.flashObject.as_setGraphicsPreset(presetNum)
        return

    def as_isPresetAppliedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_isPresetApplied()
        return

    def as_setCountersDataS(self, countersData):
        if self._isDAAPIInited():
            return self.flashObject.as_setCountersData(countersData)
        return

    def as_onSoundSpeakersPresetApplyS(self, isApply):
        if self._isDAAPIInited():
            return self.flashObject.as_onSoundSpeakersPresetApply(isApply)
        return

    def as_disableControlS(self, tabId, controlID, subTabId):
        if self._isDAAPIInited():
            return self.flashObject.as_disableControl(tabId, controlID, subTabId)
        return

    def as_setColorGradingTechniqueS(self, icon, label):
        if self._isDAAPIInited():
            return self.flashObject.as_setColorGradingTechnique(icon, label)
        return

    def as_setFeedbackDataProviderS(self, dataProvider):
        if self._isDAAPIInited():
            return self.flashObject.as_setFeedbackDataProvider(dataProvider)
        return

    def as_setDisabledTabsOverlayS(self, tabIndexes, text):
        if self._isDAAPIInited():
            return self.flashObject.as_setDisabledTabsOverlay(tabIndexes, text)
        return

    def as_onPhysicsSoundQualityApplyS(self, isApply):
        if self._isDAAPIInited():
            return self.flashObject.as_onPhysicsSoundQualityApply(isApply)
        return
