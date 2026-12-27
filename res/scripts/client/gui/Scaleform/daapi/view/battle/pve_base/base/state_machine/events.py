# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/base/state_machine/events.py
from __future__ import absolute_import
import typing
from frameworks_common.state_machine import StateEvent, StringEvent

class ToStateEvent(StringEvent):

    def __init__(self, widgetStateName, **kwargs):
        super(ToStateEvent, self).__init__(token=widgetStateName, **kwargs)
        return


class OneSecondEvent(StateEvent):

    @property
    def lastTime(self):
        return self.getArgument('lastTime', 0.0)

    @property
    def currentTime(self):
        return self.getArgument('currentTime', 0.0)
