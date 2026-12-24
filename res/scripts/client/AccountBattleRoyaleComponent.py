# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/AccountBattleRoyaleComponent.py
from __future__ import absolute_import
import logging, BattleRoyaleConstants as brc, AccountCommands
from BaseAccountExtensionComponent import BaseAccountExtensionComponent
from battle_royale.gui.constants import BattleRoyaleSubMode
from battle_royale.gui.prb_control.entities.regular.pre_queue.entity import BRQueueCtx
from PlayerEvents import g_playerEvents as events
from constants import QUEUE_TYPE
_logger = logging.getLogger(__name__)

class AccountBattleRoyaleComponent(BaseAccountExtensionComponent):

    def setBrCoin(self, amount, callback=None):
        _logger.debug("set battle royale coin amount: '%r'", amount)
        self.entity._doCmdIntStr(brc.CMD_BATTLE_ROYALE_OPERATE_BRCOIN, amount, '', callback)
        return

    def enqueueBattleRoyale(self, ctx):
        if not events.isPlayerEntityChanging:
            self.base.doCmdIntArr(AccountCommands.REQUEST_ID_NO_RESPONSE, AccountCommands.CMD_ENQUEUE_IN_BATTLE_QUEUE, [
             QUEUE_TYPE.BATTLE_ROYALE, ctx.getVehicleInventoryID(),
             int(ctx.getCurrentSubModeID() == BattleRoyaleSubMode.SOLO_DYNAMIC_MODE_ID)])
        return

    def dequeueBattleRoyale(self):
        if not events.isPlayerEntityChanging:
            self.base.doCmdInt(AccountCommands.REQUEST_ID_NO_RESPONSE, AccountCommands.CMD_DEQUEUE_FROM_BATTLE_QUEUE, QUEUE_TYPE.BATTLE_ROYALE)
        return
