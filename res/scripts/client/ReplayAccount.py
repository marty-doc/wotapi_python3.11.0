# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: server_side_replay/scripts/client/ReplayAccount.py
from __future__ import absolute_import
import logging, enum, BigWorld, BattleReplay
from PlayerEvents import g_playerEvents
from ReplayEvents import g_replayEvents
from helpers import dependency
from skeletons.connection_mgr import IConnectionManager
from external_strings_utils import unicode_from_utf8
import os
_logger = logging.getLogger(__name__)

class State(enum.IntEnum):
    PRE_START_REPLAY = 0
    STARTED_PLAYBACK = 1
    FINISHED_PLAYBACK = 2


class ReplayAccount(BigWorld.Entity):
    connectionMgr = dependency.descriptor(IConnectionManager)

    def __init__(self):
        self.state = State.PRE_START_REPLAY
        return

    def onBecomePlayer(self):
        _logger.info('ReplayAccount.onBecomePlayer: state=%s', self.state)
        g_replayEvents.onReplayTerminated += self.__onReplayTerminated
        if self.state == State.PRE_START_REPLAY:
            self.__start()
        elif self.state == State.STARTED_PLAYBACK:
            self.__stop()
        return

    def onBecomeNonPlayer(self):
        _logger.info('ReplayAccount.onBecomeNonPlayer')
        g_replayEvents.onReplayTerminated -= self.__onReplayTerminated
        return

    def onKickedFromServer(self, reason, kickReasonType, expiryTime):
        _logger.info('ReplayAccount: onKickedFromServer: %s %d %d', reason, kickReasonType, expiryTime)
        self.connectionMgr.setKickedFromServer(reason, kickReasonType, expiryTime)
        return

    def handleKeyEvent(self, *args, **kwargs):
        return False

    def __onReplayTerminated(self, reason):
        if reason != BigWorld.ReplayTerminatedReason.REPLAY_STOPPED_PLAYBACK:
            _logger.warning('Replay has finished abnormally, stopping')
            self.__stop()
        return

    def __start(self):
        self.state = State.STARTED_PLAYBACK
        g_playerEvents.onServerReplayEntering()
        prefsFilePath = unicode_from_utf8(BigWorld.wg_getPreferencesFilePath())[1]
        filename = os.path.join(os.path.dirname(prefsFilePath), self.filename)
        if not BattleReplay.g_replayCtrl.play(filename):
            self.__stop()
        return

    def __stop(self):
        self.state = State.FINISHED_PLAYBACK
        g_playerEvents.onServerReplayExiting()
        self.base.stopReplay()
        return


PlayerReplayAccount = ReplayAccount
