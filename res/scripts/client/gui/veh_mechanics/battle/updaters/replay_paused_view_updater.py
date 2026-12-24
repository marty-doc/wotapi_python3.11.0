# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/veh_mechanics/battle/updaters/replay_paused_view_updater.py
from __future__ import absolute_import
import BattleReplay
from ReplayEvents import g_replayEvents
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdater

class ReplayPausedViewUpdater(ViewUpdater):

    def __init__(self, *args, **kwargs):
        super(ReplayPausedViewUpdater, self).__init__(*args, **kwargs)
        self.isPaused = False
        return

    def initialize(self):
        super(ReplayPausedViewUpdater, self).initialize()
        g_replayEvents.onPause += self.__onReplayPaused
        g_replayEvents.onTimeWarpFinish += self.__onReplayTimeWarpFinished
        return

    def finalize(self):
        super(ReplayPausedViewUpdater, self).finalize()
        g_replayEvents.onPause -= self.__onReplayPaused
        g_replayEvents.onTimeWarpFinish -= self.__onReplayTimeWarpFinished
        return

    def __onReplayTimeWarpFinished(self):
        replayCtrl = BattleReplay.g_replayCtrl
        if replayCtrl.isPlaying:
            self.__onReplayPaused(replayCtrl.isPaused, True)
        return

    def __onReplayPaused(self, isPaused, forced=False):
        if forced or self.isPaused != isPaused:
            self.isPaused = isPaused
            self.view.onReplayPaused(isPaused)
        return
