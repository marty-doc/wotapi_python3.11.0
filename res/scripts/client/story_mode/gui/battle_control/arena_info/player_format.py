# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/battle_control/arena_info/player_format.py
from __future__ import absolute_import
from gui.battle_control.arena_info import player_format
from gui.battle_control.arena_info.player_format import PlayerFormatResult
from helpers import i18n

class StoryModeNameFormatter(player_format.PlayerFullNameFormatter):

    def format(self, vInfoVO, playerName=None):
        obj = super(StoryModeNameFormatter, self).format(vInfoVO, playerName)
        playerName = obj.playerName
        if playerName.startswith('#'):
            playerName = i18n.makeString(playerName)
        elif playerName.startswith(':'):
            playerName = obj.vehicleName
        return PlayerFormatResult(playerName, playerName, obj.playerFakeName, obj.clanAbbrev, obj.regionCode, obj.vehicleName)
