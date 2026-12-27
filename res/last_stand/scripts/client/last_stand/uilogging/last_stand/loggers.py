# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/uilogging/last_stand/loggers.py
from __future__ import absolute_import
from typing import TYPE_CHECKING
from last_stand.uilogging.last_stand.constants import NarrationLogAction, FEATURE
from uilogging.base.logger import MetricsLogger
if TYPE_CHECKING:
    from uilogging.types import ItemType

class NarrationEventLogger(MetricsLogger):
    __slots__ = ()

    def __init__(self):
        super(NarrationEventLogger, self).__init__(FEATURE)
        return

    def logStartEvent(self, item):
        self.log(NarrationLogAction.START, item)
        return

    def logEndEvent(self, item):
        self.log(NarrationLogAction.END, item)
        return
