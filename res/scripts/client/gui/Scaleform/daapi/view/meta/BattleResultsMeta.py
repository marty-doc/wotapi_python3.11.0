# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class BattleResultsMeta(AbstractWindowView):

    def saveSorting(self, iconType, sortDirection, bonusType):
        self._printOverrideError('saveSorting')
        return

    def showEventsWindow(self, questID, eventType):
        self._printOverrideError('showEventsWindow')
        return

    def getClanEmblem(self, uid, clanID):
        self._printOverrideError('getClanEmblem')
        return

    def onResultsSharingBtnPress(self):
        self._printOverrideError('onResultsSharingBtnPress')
        return

    def showUnlockWindow(self, itemId, unlockType):
        self._printOverrideError('showUnlockWindow')
        return

    def showProgressiveRewardView(self):
        self._printOverrideError('showProgressiveRewardView')
        return

    def onAppliedPremiumBonus(self):
        self._printOverrideError('onAppliedPremiumBonus')
        return

    def onShowDetailsPremium(self):
        self._printOverrideError('onShowDetailsPremium')
        return

    def onShowDetailsWotPlus(self):
        self._printOverrideError('onShowDetailsWotPlus')
        return

    def onShowManageableXPScreen(self):
        self._printOverrideError('onShowManageableXPScreen')
        return

    def showDogTagWindow(self, componentId):
        self._printOverrideError('showDogTagWindow')
        return

    def showVehicleStats(self, vehCD):
        self._printOverrideError('showVehicleStats')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setClanEmblemS(self, uid, iconTag):
        if self._isDAAPIInited():
            return self.flashObject.as_setClanEmblem(uid, iconTag)
        return

    def as_setTeamInfoS(self, uid, iconTag, teamName):
        if self._isDAAPIInited():
            return self.flashObject.as_setTeamInfo(uid, iconTag, teamName)
        return

    def as_setIsInBattleQueueS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setIsInBattleQueue(value)
        return
