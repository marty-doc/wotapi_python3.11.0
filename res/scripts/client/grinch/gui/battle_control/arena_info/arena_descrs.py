# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/battle_control/arena_info/arena_descrs.py
from __future__ import absolute_import
import BattleReplay
from grinch.skeletons.battle_controller import IGrinchController
from gui.battle_control.arena_info.arena_descrs import ArenaWithLabelDescription
from helpers import dependency

class GrinchArenaDescription(ArenaWithLabelDescription):
    _grinchController = dependency.descriptor(IGrinchController)

    def isInvitationEnabled(self):
        replayCtrl = BattleReplay.g_replayCtrl
        return not replayCtrl.isPlaying

    def getScreenIcon(self):
        return self._grinchController.prbHintManager.getHintImagePath()
