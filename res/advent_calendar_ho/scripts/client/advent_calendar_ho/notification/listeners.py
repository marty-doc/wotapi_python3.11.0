# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar_ho/scripts/client/advent_calendar_ho/notification/listeners.py
from __future__ import absolute_import
from advent_calendar.notification import DoorsAvailableListener as BaseDoorsAvailableListener
from advent_calendar_ho.gui.feature.constants import DOORS_AVAILABLE_NOTIFICATION_NAME
from advent_calendar_ho.gui.impl.lobby.feature.helpers import isHolidayOpsActive
from gui.shared import EVENT_BUS_SCOPE
from helpers.events_handler import EventsHandler
from holiday_ops.gui.shared.events import InitialNotificationEvent

class DoorsAvailableListener(BaseDoorsAvailableListener, EventsHandler):
    _POPUP_NOTIFICATION_DELAY_WITH_HO = 90

    def _getListeners(self):
        return super(DoorsAvailableListener, self)._getListeners() + (
         (
          InitialNotificationEvent.INITIAL_NOTIFICATION_SHOWN, self.__onNotificationShown, EVENT_BUS_SCOPE.LOBBY),)

    def _getDelay(self):
        if isHolidayOpsActive():
            return self._POPUP_NOTIFICATION_DELAY_WITH_HO
        return super(DoorsAvailableListener, self)._getDelay()

    def _getNotificationName(self):
        if isHolidayOpsActive():
            return DOORS_AVAILABLE_NOTIFICATION_NAME
        return super(DoorsAvailableListener, self)._getNotificationName()

    def __onNotificationShown(self, _):
        self._tryNotify()
        return
