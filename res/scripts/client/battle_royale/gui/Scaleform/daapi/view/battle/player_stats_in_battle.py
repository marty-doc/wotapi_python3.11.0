# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/battle/player_stats_in_battle.py
from __future__ import absolute_import
import logging, BigWorld
from constants import ARENA_BONUS_TYPE
from gui.Scaleform.daapi.view.meta.BattleRoyalePlayerStatsMeta import BattleRoyalePlayerStatsMeta
from gui.Scaleform.locale.BATTLE_ROYALE import BATTLE_ROYALE
from gui.battle_control import avatar_getter
from gui.server_events.battle_royale_formatters import IngameBattleRoyaleResultsViewDataFormatter
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from skeletons.gui.game_control import IBattleRoyaleController
_logger = logging.getLogger(__name__)

class BattleRoyalePlayerStats(BattleRoyalePlayerStatsMeta):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    __battleRoyaleController = dependency.descriptor(IBattleRoyaleController)

    def __init__(self):
        super(BattleRoyalePlayerStats, self).__init__()
        self.__isInSquad = False
        return

    def _populate(self):
        super(BattleRoyalePlayerStats, self)._populate()
        deathScreenCtrl = self.__sessionProvider.dynamic.deathScreen
        if deathScreenCtrl:
            deathScreenCtrl.onShowDeathScreen += self.__onShowDeathScreen
            deathScreenCtrl.onHideDeathScreen += self.__onHideDeathScreen
        arena = avatar_getter.getArena()
        if arena:
            self.__isInSquad = arena.bonusType == ARENA_BONUS_TYPE.BATTLE_ROYALE_SQUAD
        else:
            _logger.warning("Couldn't detect squad mode because arena is not defined!")
        if self.__isInSquad:
            title = BATTLE_ROYALE.PLAYERSTATS_TITLE
        else:
            title = ''
        self.as_setInitDataS(title)
        return

    def _destroy(self):
        deathScreenCtrl = self.__sessionProvider.dynamic.deathScreen
        if deathScreenCtrl:
            deathScreenCtrl.onShowDeathScreen -= self.__onShowDeathScreen
            deathScreenCtrl.onHideDeathScreen -= self.__onHideDeathScreen
        super(BattleRoyalePlayerStats, self)._destroy()
        return

    def __onHideDeathScreen(self):
        self.as_setDataS([])
        return

    def __onShowDeathScreen(self):
        self.as_setDataS(IngameBattleRoyaleResultsViewDataFormatter(self.__sessionProvider, {}).getSummaryStats())
        if self.__battleRoyaleController.isStPatrick():
            self.__setStpCoins()
        return

    def __setStpCoins(self):
        vehicle = BigWorld.entity(BigWorld.player().playerVehicleID)
        stPatrickComp = vehicle.dynamicComponents.get('vehicleBRStPatrickComponent')
        if stPatrickComp:
            brComponent = self.__sessionProvider.arenaVisitor.getComponentSystem().battleRoyaleComponent
            self.as_setStpCoinsS(initial=stPatrickComp.totalCoins, factor=brComponent.dailyBonusFactor)
        return
