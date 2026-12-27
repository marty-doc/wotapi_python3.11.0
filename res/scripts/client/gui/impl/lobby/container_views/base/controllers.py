# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/container_views/base/controllers.py
import typing
from Event import Event
from helpers import dependency
from gui.impl.lobby.container_views.base.events import ComponentEventsBase
from skeletons.gui.shared import IItemsCache
if typing.TYPE_CHECKING:
    from typing import Callable, List, Tuple

class InteractionController(object):
    itemsCache = dependency.descriptor(IItemsCache)

    def __init__(self, view=None):
        self.__eventsProvider = self._getEventsProvider()
        self.__view = view
        return

    @property
    def context(self):
        return self.view.context

    @property
    def eventsProvider(self):
        return self.__eventsProvider

    @property
    def view(self):
        return self.__view

    def subscribe(self):
        for event, handler in self._getEvents():
            event += handler

        return

    def unsubscribe(self):
        for event, handler in self._getEvents():
            event -= handler

        return

    def refresh(self):
        self.view.refresh()
        return

    def _getEventsProvider(self):
        raise NotImplementedError
        return

    def _getEvents(self):
        return []
