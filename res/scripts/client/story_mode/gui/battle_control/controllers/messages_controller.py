# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/battle_control/controllers/messages_controller.py
from __future__ import absolute_import
import BattleReplay
from gui.battle_control.controllers.msgs_ctrl import BattleMessagesController, BattleMessagesPlayer

class StoryModeBattleMessagesController(BattleMessagesController):

    def showDestructibleEntityDestroyedMessage(self, avatar, destructibleID, attackerID):
        self.onShowDestructibleEntityMessageByCode('BUNKER_DESTROYED', destructibleID, attackerID)
        return


class StoryModeBattleMessagesPlayer(BattleMessagesPlayer):

    def showDestructibleEntityDestroyedMessage(self, avatar, destructibleID, attackerID):
        if BattleReplay.g_replayCtrl.isTimeWarpInProgress:
            return
        self.onShowDestructibleEntityMessageByCode('BUNKER_DESTROYED', destructibleID, attackerID)
        return
