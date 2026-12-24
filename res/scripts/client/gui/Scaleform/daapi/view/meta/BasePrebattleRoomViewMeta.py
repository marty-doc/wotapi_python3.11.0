# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BasePrebattleRoomViewMeta.py
from gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView import AbstractRallyView

class BasePrebattleRoomViewMeta(AbstractRallyView):

    def requestToReady(self, value):
        self._printOverrideError('requestToReady')
        return

    def requestToLeave(self):
        self._printOverrideError('requestToLeave')
        return

    def showPrebattleSendInvitesWindow(self):
        self._printOverrideError('showPrebattleSendInvitesWindow')
        return

    def canSendInvite(self):
        self._printOverrideError('canSendInvite')
        return

    def canKickPlayer(self):
        self._printOverrideError('canKickPlayer')
        return

    def isPlayerReady(self):
        self._printOverrideError('isPlayerReady')
        return

    def isPlayerCreator(self):
        self._printOverrideError('isPlayerCreator')
        return

    def isReadyBtnEnabled(self):
        self._printOverrideError('isReadyBtnEnabled')
        return

    def isLeaveBtnEnabled(self):
        self._printOverrideError('isLeaveBtnEnabled')
        return

    def getClientID(self):
        self._printOverrideError('getClientID')
        return

    def as_setRosterListS(self, team, assigned, rosters):
        if self._isDAAPIInited():
            return self.flashObject.as_setRosterList(team, assigned, rosters)
        return

    def as_setPlayerStateS(self, team, assigned, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerState(team, assigned, data)
        return

    def as_enableLeaveBtnS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_enableLeaveBtn(value)
        return

    def as_enableReadyBtnS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_enableReadyBtn(value)
        return

    def as_setCoolDownForReadyButtonS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCoolDownForReadyButton(value)
        return

    def as_resetReadyButtonCoolDownS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_resetReadyButtonCoolDown()
        return

    def as_toggleReadyBtnS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_toggleReadyBtn(value)
        return

    def as_refreshPermissionsS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_refreshPermissions()
        return
