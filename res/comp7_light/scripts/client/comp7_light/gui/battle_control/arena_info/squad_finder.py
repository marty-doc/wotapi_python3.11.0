# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/battle_control/arena_info/squad_finder.py
from __future__ import absolute_import
from future.utils import lrange
from gui.battle_control.arena_info.squad_finder import TeamScopeNumberingFinder

class Comp7LightTeamScopeNumberingFinder(TeamScopeNumberingFinder):
    __slots__ = ()

    @classmethod
    def _getSquadRange(cls):
        return lrange(2, 8)
