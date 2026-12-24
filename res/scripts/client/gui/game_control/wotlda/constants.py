# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_control/wotlda/constants.py
from __future__ import absolute_import
import enum
from future.utils import listvalues

class SupportedWotldaLoadoutType(enum.Enum):
    EASY_TANK_EQUIP = 'easy_tank_equip'
    RANDOM = 'random'
    ONSLAUGHT = 'comp7'
    CREW = 'crew'


class SupportedWTRRange(enum.Enum):
    GOLD = 'gold'
    LEGEND = 'legend'

    @staticmethod
    def allRanges():
        return listvalues(SupportedWTRRange.__members__)


EQUIPMENT_ARCHETYPE_1 = 'equipment_archetype_id_1'
EQUIPMENT_ARCHETYPE_2 = 'equipment_archetype_id_2'
EQUIPMENT_ARCHETYPE_3 = 'equipment_archetype_id_3'
LOADOUT_USAGE_PERCENTAGE = 'usage_percentage'
LAST_UPDATE_TIMESTAMP = 'updated_at'
ExpectedArchetypes = {
 13, 
 14, 
 15, 
 16, 
 17, 
 18, 
 19, 
 20, 
 21, 
 22, 
 23, 
 24, 
 25, 
 26, 
 27, 
 28, 
 29, 
 30, 
 31, 
 32, 
 33}

class OptDeviceAssistType(enum.Enum):
    NODATA = 0
    NORMAL = 1
    LINKED = 2
    COMBINED = 3
