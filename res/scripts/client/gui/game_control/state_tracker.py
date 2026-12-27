# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_control/state_tracker.py
from __future__ import absolute_import, print_function
import logging, operator
from gui.shared import g_eventBus, events
from shared_utils import safeForEach
from skeletons.gui.game_control import IGameStateTracker, IGameController
_logger = logging.getLogger(__name__)

class GameStateTracker(IGameStateTracker):

    def __init__(self):
        super(GameStateTracker, self).__init__()
        self._controllers = []
        return

    def init(self):
        g_eventBus.addListener(events.GUICommonEvent.LOBBY_VIEW_LOADED, self.onLobbyInited)
        return

    def fini(self):
        g_eventBus.removeListener(events.GUICommonEvent.LOBBY_VIEW_LOADED, self.onLobbyInited)
        del self._controllers[:]
        return

    def onAccountShowGUI(self, ctx):
        self.onLobbyStarted(ctx)
        return

    def onConnected(self):
        self._invoke('onConnected')
        return

    def onDisconnected(self):
        self._invoke('onDisconnected')
        return

    def onAvatarBecomePlayer(self):
        self._invoke('onAvatarBecomePlayer')
        return

    def onAccountBecomePlayer(self):
        self._invoke('onAccountBecomePlayer')
        return

    def onAccountBecomeNonPlayer(self):
        self._invoke('onAccountBecomeNonPlayer')
        return

    def onLobbyStarted(self, ctx):
        self._invoke('onLobbyStarted', ctx)
        return

    def onLobbyInited(self, event):
        self._invoke('onLobbyInited', event)
        return

    def onServerReplayEntering(self):
        self._invoke('onServerReplayEntering')
        return

    def onServerReplayExiting(self):
        self._invoke('onServerReplayExiting')
        return

    def addController(self, controller):
        if not isinstance(controller, IGameController):
            _logger.error('Controller should implements IGameController')
        self._controllers.append(controller)
        return

    def removeController(self, controller):
        if not isinstance(controller, IGameController):
            _logger.error('Controller should implements IGameController')
        self._controllers.remove(controller)
        return

    def _invoke(self, method, *args):
        safeForEach(operator.methodcaller(method, *args), self._controllers)
        return
