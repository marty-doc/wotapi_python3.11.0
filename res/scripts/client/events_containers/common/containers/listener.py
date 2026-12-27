# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/events_containers/common/containers/listener.py
from __future__ import absolute_import
import typing
from events_handler import EventsHandler
from events_containers.common.containers.interfaces import IClientEventsContainerListener
if typing.TYPE_CHECKING:
    from events_containers.common.containers.interfaces import IClientEventsContainer

class ContainersListener(EventsHandler, IClientEventsContainerListener):

    def subscribeTo(self, events, raiseException=False):
        super(ContainersListener, self).subscribeTo(events, raiseException)
        return

    def lateSubscribeTo(self, events):
        if events is not None:
            events.lateSubscribe(self)
        return
