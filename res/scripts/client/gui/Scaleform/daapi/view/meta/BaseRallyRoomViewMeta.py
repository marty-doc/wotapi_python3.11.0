# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py
from gui.Scaleform.daapi.view.lobby.rally.BaseRallyView import BaseRallyView

class BaseRallyRoomViewMeta(BaseRallyView):

    def assignSlotRequest(self, slotIndex, playerId):
        self._printOverrideError('assignSlotRequest')
        return

    def leaveSlotRequest(self, playerId):
        self._printOverrideError('leaveSlotRequest')
        return

    def onSlotsHighlihgtingNeed(self, databaseID):
        self._printOverrideError('onSlotsHighlihgtingNeed')
        return

    def chooseVehicleRequest(self):
        self._printOverrideError('chooseVehicleRequest')
        return

    def inviteFriendRequest(self):
        self._printOverrideError('inviteFriendRequest')
        return

    def toggleReadyStateRequest(self):
        self._printOverrideError('toggleReadyStateRequest')
        return

    def ignoreUserRequest(self, slotIndex):
        self._printOverrideError('ignoreUserRequest')
        return

    def editDescriptionRequest(self, description):
        self._printOverrideError('editDescriptionRequest')
        return

    def showFAQWindow(self):
        self._printOverrideError('showFAQWindow')
        return

    def as_updateRallyS(self, rally):
        if self._isDAAPIInited():
            return self.flashObject.as_updateRally(rally)
        return

    def as_setMembersS(self, hasRestrictions, slots):
        if self._isDAAPIInited():
            return self.flashObject.as_setMembers(hasRestrictions, slots)
        return

    def as_setMemberStatusS(self, slotIndex, status):
        if self._isDAAPIInited():
            return self.flashObject.as_setMemberStatus(slotIndex, status)
        return

    def as_setMemberOfflineS(self, slotIndex, isOffline):
        if self._isDAAPIInited():
            return self.flashObject.as_setMemberOffline(slotIndex, isOffline)
        return

    def as_setMemberVehicleS(self, slotIdx, slotCost, veh):
        if self._isDAAPIInited():
            return self.flashObject.as_setMemberVehicle(slotIdx, slotCost, veh)
        return

    def as_setActionButtonStateS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setActionButtonState(data)
        return

    def as_setCommentS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setComment(value)
        return

    def as_getCandidatesDPS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_getCandidatesDP()
        return

    def as_highlightSlotsS(self, slotsIdx):
        if self._isDAAPIInited():
            return self.flashObject.as_highlightSlots(slotsIdx)
        return

    def as_setVehiclesTitleS(self, value, tooltip):
        if self._isDAAPIInited():
            return self.flashObject.as_setVehiclesTitle(value, tooltip)
        return
