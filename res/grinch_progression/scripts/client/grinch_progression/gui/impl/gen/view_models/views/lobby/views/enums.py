# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/enums.py
from enum import Enum

class MissionTypeEnum(Enum):
    RANDOM = 'random'
    CARRIER = 'carrier'
    DEFENDER = 'defender'
    ASSAULT = 'assault'


class VehicleRole(Enum):
    CARRIER = 'carrier'
    SUPPORT = 'support'
    ASSAULT = 'assault'


class RewardRarity(Enum):
    COMMON = 'common'
    RARE = 'rare'
    EPIC = 'epic'


class RewardState(Enum):
    NOTAVAILABLE = 'notAvailable'
    AVAILABLE = 'available'
    CLAIMED = 'claimed'


class HintState(Enum):
    NONE = 'none'
    VEHICLE = 'vehicle'
    COINS = 'coins'
    BATTLE = 'battle'
    MOVE = 'move'
    MISSIONS = 'missions'
    FINISH = 'finish'
