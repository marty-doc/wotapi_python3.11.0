# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyalePlayersPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleRoyalePlayersPanelMeta(BaseDAAPIComponent):

    def switchToPlayer(self, vehicleID):
        self._printOverrideError('switchToPlayer')
        return

    def as_setPlayersDataS(self, data, lostIndex):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayersData(data, lostIndex)
        return

    def as_setRespawnVisibilityS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_setRespawnVisibility(isVisible)
        return

    def as_setIsSquadModeS(self, isSquadMode):
        if self._isDAAPIInited():
            return self.flashObject.as_setIsSquadMode(isSquadMode)
        return
