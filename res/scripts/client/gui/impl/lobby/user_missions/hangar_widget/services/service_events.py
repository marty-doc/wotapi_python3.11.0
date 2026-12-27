# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py
from __future__ import absolute_import
from PlayerEvents import g_playerEvents
from gui.shared import g_eventBus, events

class ServiceEvents(object):

    def stopListening(self):
        raise NotImplementedError
        return

    def startListening(self):
        raise NotImplementedError
        return

    def startServiceEvents(self):
        g_eventBus.addListener(events.GUICommonEvent.LOBBY_VIEW_LOADED, self.__onLobbyInited)
        g_playerEvents.onAccountBecomeNonPlayer += self.__onAccountBecomeNonPlayer
        return

    def stopServiceEvents(self):
        g_eventBus.removeListener(events.GUICommonEvent.LOBBY_VIEW_LOADED, self.__onLobbyInited)
        g_playerEvents.onAccountBecomeNonPlayer -= self.__onAccountBecomeNonPlayer
        return

    def __onLobbyInited(self, *_):
        self.startListening()
        return

    def __onAccountBecomeNonPlayer(self):
        self.stopListening()
        return
