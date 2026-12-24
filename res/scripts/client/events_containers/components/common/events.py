# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/events_containers/components/common/events.py
from __future__ import absolute_import
import weakref
from events_containers.common.containers import ClientEventsContainerDebugger

class ClientComponentEventsDebugger(ClientEventsContainerDebugger):
    _EVENTS_DEBUG_PREFIX = ''

    def __init__(self, events, component):
        super(ClientComponentEventsDebugger, self).__init__(events)
        self.__componentRef = weakref.ref(component)
        self.__entityID = component.entity.id
        return

    def _getDebugPrefix(self):
        return ('[{}][{}][{}]').format(self._EVENTS_DEBUG_PREFIX, self.__entityID, self.__componentRef())
