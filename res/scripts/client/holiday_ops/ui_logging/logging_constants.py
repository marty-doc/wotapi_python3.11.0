# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/ui_logging/logging_constants.py
from __future__ import absolute_import
from enum import Enum
from holiday_ops.gui.ho_constants import EnvironmentState
FEATURE = 'holiday_ops_2027'

class HOObjects(str, Enum):
    TOWER = 'tower'


class HOLogActions(str, Enum):
    CLICK = 'click'


class HOEnvironmentStates(str, Enum):
    DAY = 'day'
    NIGHT = 'night'


class HOParentScreens(str, Enum):
    HANGAR = 'hangar'


ENVIRONMENT_STATE_MAPPING = {(EnvironmentState.DAY): (HOEnvironmentStates.DAY), 
   (EnvironmentState.NIGHT): (HOEnvironmentStates.NIGHT)}
