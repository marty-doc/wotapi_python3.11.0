# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/AdventCalendarAccountComponent.py
from __future__ import absolute_import
import typing
from BaseAccountExtensionComponent import BaseAccountExtensionComponent
from advent_calendar_common import advent_calendar_account_commands
if typing.TYPE_CHECKING:
    from typing import Callable, Optional

class AdventCalendarAccountComponent(BaseAccountExtensionComponent):

    def openAdventCalendarDoor(self, dayID, currency='', callback=None):
        proxy = (lambda requestID, resultID, errorStr: callback(resultID, errorStr)) if callback is not None else None
        self.account._doCmdIntStr(advent_calendar_account_commands.CMD_OPEN_ADVENT_CALENDAR_DOOR, dayID, currency, proxy)
        return
