# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py
from gui.Scaleform.framework.entities.View import View

class TrainingRoomBaseMeta(View):

    def showTrainingSettings(self):
        self._printOverrideError('showTrainingSettings')
        return

    def selectCommonVoiceChat(self, index):
        self._printOverrideError('selectCommonVoiceChat')
        return

    def selectObserver(self, isObserver):
        self._printOverrideError('selectObserver')
        return

    def startTraining(self):
        self._printOverrideError('startTraining')
        return

    def swapTeams(self):
        self._printOverrideError('swapTeams')
        return

    def changeTeam(self, accID, slot):
        self._printOverrideError('changeTeam')
        return

    def closeTrainingRoom(self):
        self._printOverrideError('closeTrainingRoom')
        return

    def showPrebattleInvitationsForm(self):
        self._printOverrideError('showPrebattleInvitationsForm')
        return

    def onEscape(self):
        self._printOverrideError('onEscape')
        return

    def canSendInvite(self):
        self._printOverrideError('canSendInvite')
        return

    def canChangeSetting(self):
        self._printOverrideError('canChangeSetting')
        return

    def canChangePlayerTeam(self):
        self._printOverrideError('canChangePlayerTeam')
        return

    def canStartBattle(self):
        self._printOverrideError('canStartBattle')
        return

    def canAssignToTeam(self, team):
        self._printOverrideError('canAssignToTeam')
        return

    def canDestroyRoom(self):
        self._printOverrideError('canDestroyRoom')
        return

    def getPlayerTeam(self, accID):
        self._printOverrideError('getPlayerTeam')
        return

    def as_setObserverS(self, isObserver):
        if self._isDAAPIInited():
            return self.flashObject.as_setObserver(isObserver)
        return

    def as_updateCommentS(self, commentStr):
        if self._isDAAPIInited():
            return self.flashObject.as_updateComment(commentStr)
        return

    def as_updateMapS(self, arenaTypeID, maxPlayersCount, arenaName, title, arenaSubType, descriptionStr, battleTypeIco, additionalInfo, isObserverModeEnabled):
        if self._isDAAPIInited():
            return self.flashObject.as_updateMap(arenaTypeID, maxPlayersCount, arenaName, title, arenaSubType, descriptionStr, battleTypeIco, additionalInfo, isObserverModeEnabled)
        return

    def as_updateTimeoutS(self, roundLenString):
        if self._isDAAPIInited():
            return self.flashObject.as_updateTimeout(roundLenString)
        return

    def as_setTeam1S(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setTeam1(data)
        return

    def as_setTeam2S(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setTeam2(data)
        return

    def as_setOtherS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setOther(data)
        return

    def as_setInfoS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInfo(data)
        return

    def as_setArenaVoipChannelsS(self, arenaVoipChannels):
        if self._isDAAPIInited():
            return self.flashObject.as_setArenaVoipChannels(arenaVoipChannels)
        return

    def as_disableControlsS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_disableControls(value)
        return

    def as_startCoolDownVoiceChatS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_startCoolDownVoiceChat(time)
        return

    def as_startCoolDownObserverS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_startCoolDownObserver(time)
        return

    def as_startCoolDownSettingS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_startCoolDownSetting(time)
        return

    def as_startCoolDownSwapButtonS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_startCoolDownSwapButton(time)
        return

    def as_setPlayerStateInTeam1S(self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerStateInTeam1(uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)
        return

    def as_setPlayerStateInTeam2S(self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerStateInTeam2(uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)
        return

    def as_setPlayerStateInOtherS(self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerStateInOther(uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)
        return

    def as_setPlayerTagsInTeam1S(self, uid, tags):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerTagsInTeam1(uid, tags)
        return

    def as_setPlayerTagsInTeam2S(self, uid, tags):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerTagsInTeam2(uid, tags)
        return

    def as_setPlayerTagsInOtherS(self, uid, tags):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerTagsInOther(uid, tags)
        return

    def as_enabledCloseButtonS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_enabledCloseButton(value)
        return

    def as_setStartButtonStateS(self, enabled, tooltip=None):
        if self._isDAAPIInited():
            return self.flashObject.as_setStartButtonState(enabled, tooltip)
        return
