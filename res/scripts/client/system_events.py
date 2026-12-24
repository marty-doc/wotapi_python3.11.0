# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/system_events.py
from __future__ import absolute_import
from events_container import EventsContainer

class SystemEvents(EventsContainer):

    def __init__(self):
        super(SystemEvents, self).__init__()
        self.onBeforeSend = self._createEvent()
        self.onDependencyConfigReady = self._createEvent()
        self.onDependenciesReady = self._createEvent()
        self.onFestivityConfigReady = self._createEvent()
        return


g_systemEvents = SystemEvents()
