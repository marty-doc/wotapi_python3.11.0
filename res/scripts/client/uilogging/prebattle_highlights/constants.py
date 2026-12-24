# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/prebattle_highlights/constants.py
from __future__ import absolute_import
from enum import Enum
FEATURE = 'prebattle_highlights'

class PrebattleHighlightsLogAction(Enum):
    VIEWED = 'viewed'
    COLLAPSE = 'collapse'


class PrebattleHighlightsLogKeys(Enum):
    PBH = 'pbh'
    PBH_OUT_OF_FOCUS = 'pbh_out_of_focus'
    FULLY_VIEWED = 'fully_viewed'
    ESC = 'esc'
    SETTINGS_PBH = 'settings_pbh'
    SETTINGS_HISTORICAL = 'settings_historical'
    NOT_ENOUGH_TIME = 'not_enough_time'
