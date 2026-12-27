# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/skeletons/__init__.py
from __future__ import absolute_import
from advent_calendar.gui.game_control.advent_calendar_controller import AdventCalendarController
from advent_calendar.skeletons.game_controller import IAdventCalendarController
from gui.shared.system_factory import registerGameControllers

def registerAdventCalendarController():
    registerGameControllers([
     (
      IAdventCalendarController, AdventCalendarController, False)])
    return
