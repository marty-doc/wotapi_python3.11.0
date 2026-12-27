# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/FLAvatarComponent.py
from __future__ import absolute_import
import BattleReplay
from ReservesEvents import randomReservesEvents
from frontline_common.constants import CallbackDataNames
from frontline.FLReplayController import FLReplayController
from skeletons.gui.battle_session import IBattleSessionProvider
from helpers import dependency
from script_component.DynamicScriptComponent import DynamicScriptComponent

class FLAvatarComponent(DynamicScriptComponent):
    __guiSessionProvider = dependency.descriptor(IBattleSessionProvider)

    def onDestroy(self):
        FLReplayController.delDataCallback(CallbackDataNames.FL_MODIFIER, randomReservesEvents.onChangedReservesModifier)
        super(FLAvatarComponent, self).onDestroy()
        return

    def _onAvatarReady(self):
        if not BattleReplay.g_replayCtrl.isPlaying:
            modifier = self.entity.arenaExtraData.get('reservesModifier')
            FLReplayController.serializeCallbackData(CallbackDataNames.FL_MODIFIER, (modifier,))
            randomReservesEvents.onChangedReservesModifier(modifier)
        FLReplayController.setDataCallback(CallbackDataNames.FL_MODIFIER, randomReservesEvents.onChangedReservesModifier)
        return

    def callCtrl(self, func, *args):
        respawnCtrl = self.__guiSessionProvider.dynamic.respawn
        if respawnCtrl:
            getattr(respawnCtrl, func, (lambda *x: None))(*args)
        return

    def updateRespawnVehicles(self, vehsList):
        self.callCtrl('updateRespawnVehicles', vehsList)
        return

    def updateRespawnCooldowns(self, cooldowns):
        cooldowns = {item['vehTypeCompDescr']: item['endOfCooldownPiT'] for item in cooldowns}
        self.callCtrl('updateRespawnCooldowns', cooldowns)
        return

    def updateRespawnInfo(self, respawnInfo):
        self.callCtrl('updateRespawnInfo', respawnInfo)
        return

    def updateVehicleLimits(self, respawnLimits):
        respawnLimits = {item['group']: item['vehTypeCompDescrs'] for item in respawnLimits}
        self.callCtrl('updateVehicleLimits', respawnLimits)
        return

    def onTeamLivesRestored(self, teams):
        self.callCtrl('restoredTeamRespawnLives', teams)
        return

    def updatePlayerLives(self, lives):
        self.callCtrl('updatePlayerRespawnLives', lives)
        return
