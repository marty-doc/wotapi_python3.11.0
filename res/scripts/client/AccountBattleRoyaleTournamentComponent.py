# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py
from __future__ import absolute_import
import logging, BigWorld
from helpers import dependency
from skeletons.gui.game_control import IBattleRoyaleTournamentController
import BattleRoyaleTournament
_logger = logging.getLogger(__name__)

class AccountBattleRoyaleTournamentComponent(BigWorld.StaticScriptComponent):
    __battleRoyaleTournamentController = dependency.descriptor(IBattleRoyaleTournamentController)

    def setParticipants(self, participants):
        _logger.debug("got tournament participants: '%r'", participants)
        self.__battleRoyaleTournamentController.updateParticipants(participants)
        return

    def setTournamentToken(self, token):
        _logger.debug("got joined tournament token: '%r'", token)
        self.__battleRoyaleTournamentController.selectBattleRoyaleTournament(token)
        return

    def tournamentJoin(self, tournamentID, callback=None):
        self.entity._doCmdIntStr(BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_JOIN, 0, tournamentID, callback)
        return

    def tournamentLeave(self, callback=None):
        self.entity._doCmdIntStr(BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_LEAVE, 0, '', callback)
        return

    def tournamentReady(self, vehInvID, tournamentID, callback=None):
        self.entity._doCmdIntStr(BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_READY, vehInvID, tournamentID, callback)
        return

    def tournamentNotReady(self, tournamentID, callback=None):
        self.entity._doCmdIntStr(BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_NOT_READY, 0, tournamentID, callback)
        return

    def tournamentForceStart(self, mapID, callback=None):
        self.entity._doCmdIntStr(BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_START_BATTLE, mapID, '', callback)
        return
