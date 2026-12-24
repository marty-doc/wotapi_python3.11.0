# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/battle_control/arena_info/ls_arena_descrs.py
from __future__ import absolute_import
import BattleReplay
from gui.battle_control.arena_info.arena_descrs import ArenaWithLabelDescription

class LSArenaDescription(ArenaWithLabelDescription):

    def isInvitationEnabled(self):
        replayCtrl = BattleReplay.g_replayCtrl
        return not replayCtrl.isPlaying

    def getArenaBonusType(self):
        return self._visitor.getArenaBonusType()
