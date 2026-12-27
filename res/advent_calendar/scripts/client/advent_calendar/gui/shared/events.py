# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/gui/shared/events.py
from __future__ import absolute_import
from gui.shared.events import HasCtxEvent

class AdventCalendarEvent(HasCtxEvent):
    PROGRESSION_REWARD_VIEWED = 'progressionRewardViewed'
    CHANGE_BLUR_STATUS = 'changeBlurStatus'
    INTRO_CLOSE_STARTED = 'introCloseStarted'
