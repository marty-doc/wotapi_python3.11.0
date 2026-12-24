# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/live_ops_web_events/entry_point_base.py
from enum import Enum
from frameworks.wulf import ViewModel

class State(Enum):
    PRE_EVENT = 'preEvent'
    EVENT_ACTIVE = 'eventActive'
    POST_EVENT = 'postEvent'


class EntryPointBase(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(EntryPointBase, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return State(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getPreviousState(self):
        return State(self._getString(1))

    def setPreviousState(self, value):
        self._setString(1, value.value)
        return

    def _initialize(self):
        super(EntryPointBase, self)._initialize()
        self._addStringProperty('state')
        self._addStringProperty('previousState')
        return
