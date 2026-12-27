# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/lobby_state_machine/events.py
from __future__ import absolute_import
from gui.shared.event_bus import SharedEvent
from gui.shared.events import NavigationEvent

class _BackNavigationEvent(SharedEvent):
    EVENT_ID = 'backNavigationEvent'

    def __init__(self, requestingState=None):
        super(_BackNavigationEvent, self).__init__(eventType=self.EVENT_ID)
        self.requestingState = requestingState
        return


class _BackNavigationGeneratedNavigationEvent(NavigationEvent):

    def __init__(self, targetStateID, params, shouldKillView):
        super(_BackNavigationGeneratedNavigationEvent, self).__init__(targetStateID, params)
        self.shouldKillView = shouldKillView
        return


class _NonViewClosingBackNavigationEvent(_BackNavigationEvent):
    EVENT_ID = 'nonViewClosingBackNavigationEvent'


class _StopEvent(NavigationEvent):
    pass
