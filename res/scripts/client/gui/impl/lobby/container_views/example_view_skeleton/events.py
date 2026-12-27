# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/container_views/example_view_skeleton/events.py
from gui.impl.lobby.container_views.base.events import ComponentEventsBase

class ExampleComponentViewEvents(ComponentEventsBase):

    def __init__(self):
        super(ExampleComponentViewEvents, self).__init__()
        self.onSelected = self._createEvent()
        self.onSomethingElse = self._createEvent()
        return
