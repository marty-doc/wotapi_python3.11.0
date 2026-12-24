# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/TeamInfoPBHComponent.py
from __future__ import absolute_import
import logging, BattleReplay, BigWorld
from helpers import isPlayerAvatar, dependency
from script_component.DynamicScriptComponent import DynamicScriptComponent
from skeletons.gui.battle_session import IBattleSessionProvider
_logger = logging.getLogger(__name__)

class TeamInfoPBHComponent(DynamicScriptComponent):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, *_, **__):
        super(TeamInfoPBHComponent, self).__init__(*_, **__)
        _logger.debug('[PBH] TeamInfoPBHComponent init, winners: %s', self.winners)
        return

    def _onAvatarReady(self):
        _logger.debug('[PBH] TeamInfoPBHComponent _onAvatarReady, winners: %s', self.winners)
        self.__updateWinnersInfo()
        return

    def set_winners(self, _):
        _logger.debug('[PBH] TeamInfoPBHComponent set winners: %s', self.winners)
        if self._isAvatarReady:
            self.__updateWinnersInfo()
        return

    def __updateWinnersInfo(self):
        _logger.debug('[PBH] TeamInfoPBHComponent update winners info: winners %s', self.winners)
        pbhCtrl = self.__sessionProvider.dynamic.prebattleHighlightsController
        if pbhCtrl is not None and not BattleReplay.isPlaying():
            winners = [self.__convertWinnerToDict(winner) for winner in self.winners]
            pbhCtrl.setWinnersStats(winners)
        return

    @classmethod
    def getInstance(cls):
        if not isPlayerAvatar():
            return
        else:
            player = BigWorld.player()
            if not player:
                return
            if not player.arena or not player.arena.teamInfo:
                return
            return getattr(player.arena.teamInfo, 'pbh', None)

    def __convertWinnerToDict(self, winner):
        winnerDict = {}
        winnerDict['id'] = winner['id']
        winnerDict['stats'] = {stat['name']: stat['value'] for stat in winner['stats']}
        return winnerDict
