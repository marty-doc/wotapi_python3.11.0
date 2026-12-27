# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/uilogging/last_stand/constants.py
from __future__ import absolute_import
from enum import Enum
FEATURE = 'ls_narration'
START_MARKER_KEY = 'start'
END_MARKER_KEY = 'end'
NARRATION_PREFIX = '#ev_last_stand_quantum'

class NarrationLogAction(Enum):
    START = 'start'
    END = 'end'
