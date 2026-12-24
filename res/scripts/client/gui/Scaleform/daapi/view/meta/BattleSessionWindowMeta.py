# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py
from gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow import PrebattleWindow

class BattleSessionWindowMeta(PrebattleWindow):

    def requestToAssignMember(self, accId):
        self._printOverrideError('requestToAssignMember')
        return

    def requestToUnassignMember(self, accId):
        self._printOverrideError('requestToUnassignMember')
        return

    def canMoveToAssigned(self, accId):
        self._printOverrideError('canMoveToAssigned')
        return

    def canMoveToUnassigned(self, accId):
        self._printOverrideError('canMoveToUnassigned')
        return

    def setSelectedFilter(self, value):
        self._printOverrideError('setSelectedFilter')
        return

    def onCantMoveS(self, accId):
        self._printOverrideError('onCantMoveS')
        return

    def as_setStartTimeS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setStartTime(value)
        return

    def as_setTotalPlayersCountS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setTotalPlayersCount(value)
        return

    def as_setInfoS(self, isTurnamentBattle, wins, map, firstTeam, secondTeam, count, description, comment, unitLetter, vehicleLevel, teamIndex):
        if self._isDAAPIInited():
            return self.flashObject.as_setInfo(isTurnamentBattle, wins, map, firstTeam, secondTeam, count, description, comment, unitLetter, vehicleLevel, teamIndex)
        return

    def as_setWinnerIfDrawS(self, value=0):
        if self._isDAAPIInited():
            return self.flashObject.as_setWinnerIfDraw(value)
        return

    def as_setNationsLimitsS(self, nations):
        if self._isDAAPIInited():
            return self.flashObject.as_setNationsLimits(nations)
        return

    def as_setClassesLimitsS(self, vehicleLevels, classesLimitsAreIdentical):
        if self._isDAAPIInited():
            return self.flashObject.as_setClassesLimits(vehicleLevels, classesLimitsAreIdentical)
        return

    def as_setCommonLimitsS(self, teamLevel, maxPlayers):
        if self._isDAAPIInited():
            return self.flashObject.as_setCommonLimits(teamLevel, maxPlayers)
        return

    def as_setPlayersCountTextS(self, playersCountText):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayersCountText(playersCountText)
        return

    def as_setFiltersS(self, data, selectedIndex):
        if self._isDAAPIInited():
            return self.flashObject.as_setFilters(data, selectedIndex)
        return
