# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/components/advent_calendar_events.py
from enum import Enum
from frameworks.wulf import ViewModel

class EventType(Enum):
    OPEN_DOOR = 'openDoor'


class AdventCalendarEvents(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(AdventCalendarEvents, self).__init__(properties=properties, commands=commands)
        return

    def getEventType(self):
        return EventType(self._getString(0))

    def setEventType(self, value):
        self._setString(0, value.value)
        return

    def getPayload(self):
        return self._getString(1)

    def setPayload(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(AdventCalendarEvents, self)._initialize()
        self._addStringProperty('eventType', EventType.OPEN_DOOR.value)
        self._addStringProperty('payload', '')
        return
