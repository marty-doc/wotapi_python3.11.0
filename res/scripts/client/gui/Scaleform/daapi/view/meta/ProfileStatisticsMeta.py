# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ProfileStatisticsMeta.py
from gui.Scaleform.daapi.view.lobby.profile.ProfileSection import ProfileSection

class ProfileStatisticsMeta(ProfileSection):

    def getData(self, data):
        self._printOverrideError('getData')
        return

    def setSeason(self, seasonId):
        self._printOverrideError('setSeason')
        return

    def showPlayersStats(self):
        self._printOverrideError('showPlayersStats')
        return

    def as_updatePlayerStatsBtnS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_updatePlayerStatsBtn(isVisible)
        return
