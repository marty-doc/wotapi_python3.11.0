# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/battle_control/arena_descr.py
from __future__ import absolute_import
from gui.battle_control.arena_info import settings
from gui.battle_control.arena_info.arena_descrs import ArenaWithLabelDescription

class ArenaDescription(ArenaWithLabelDescription):

    def getScreenIcon(self):
        return settings.DEFAULT_SCREEN_MAP_IMAGE_RES_PATH
