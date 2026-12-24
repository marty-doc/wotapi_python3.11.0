# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/helpers.py
from __future__ import absolute_import
from helpers import dependency
from holiday_ops.skeletons.game_control import IHolidayOpsController

@dependency.replace_none_kwargs(hoCtrl=IHolidayOpsController)
def isHolidayOpsActive(hoCtrl=None):
    return hoCtrl.isEnabled() or hoCtrl.isSuspended()
