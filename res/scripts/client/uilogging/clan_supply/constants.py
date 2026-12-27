# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/clan_supply/constants.py
from __future__ import absolute_import
from enum import Enum
FEATURE = 'clan_supply'

class ClanSupplyLogAction(Enum):
    CLOSE = 'close'
    OPEN = 'open'


class ClanSupplyLogKeys(Enum):
    QUESTS_SCREEN = 'tour_task_screen_window'
    PROGRESSION_SCREEN = 'map_screen_window'
    CLAN_LANDING = 'clan_landing'
    NOTIFICATION = 'notification'
    HANGAR_HEADER = 'hangar_header'
    BACK_BUTTON = 'back_button'
    SIDEBAR_PROGRESSION = 'sidebar_map'
    SIDEBAR_QUEST = 'sidebar_quest'
