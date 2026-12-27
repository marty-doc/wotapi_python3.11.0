# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/common/enums.py
from enum import Enum

class MissionCategory(Enum):
    ASSAULT = 'assault'
    SNIPER = 'sniper'
    SUPPORT = 'support'


class OperationState(Enum):
    COMPLETED_WITH_HONORS = 'completedWithHonors'
    COMPLETED = 'completed'
    ACTIVE = 'active'
    AVAILABLE = 'available'
    UNAVAILABLE = 'unavailable'
    LOCKED = 'locked'


class ParamTooltipType(Enum):
    PROGRESSION = 'progression'
    PM3_POINTS = 'pm3_points'
    CUSTOM_SIMPLE = 'custom_simple'
