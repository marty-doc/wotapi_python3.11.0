# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesRewardsLeaguesMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class RankedBattlesRewardsLeaguesMeta(BaseDAAPIComponent):

    def onStyleClick(self, styleID):
        self._printOverrideError('onStyleClick')
        return

    def as_setRewardsS(self, rewards):
        if self._isDAAPIInited():
            return self.flashObject.as_setRewards(rewards)
        return
