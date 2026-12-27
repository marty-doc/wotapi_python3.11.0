# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/AdventCalendarPersonality.py
from __future__ import absolute_import
from advent_calendar.gui.Scaleform import registerAdventCalendarScaleform
from advent_calendar.messenger import registerAdventCalendarTokenQuestsSubFormatters
from advent_calendar.notification import registerAdventNotifications
from advent_calendar.skeletons import registerAdventCalendarController

def preInit():
    registerAdventCalendarController()
    registerAdventCalendarScaleform()
    registerAdventCalendarTokenQuestsSubFormatters()
    registerAdventNotifications()
    return


def init():
    return


def start():
    return


def fini():
    return
