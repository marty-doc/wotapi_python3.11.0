# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/game_params_common/scope.py
from __future__ import absolute_import
from enum import IntEnum, unique

@unique
class GameParamsScopeFlags(IntEnum):
    BASE = 1
    CLIENT = 2
    CELL_ARENA = 4


class CellArenaScopeContext(object):
    __slots__ = ('bonusType', 'bonusCapsOverrides', 'gameplayID')

    def __init__(self, bonusType, bonusCapsOverrides, gameplayID):
        self.bonusType = bonusType
        self.bonusCapsOverrides = bonusCapsOverrides
        self.gameplayID = gameplayID
        return


def clientFilter(params):
    return bool(params & GameParamsScopeFlags.CLIENT)


def cellArenaFilter(params):
    return bool(params & GameParamsScopeFlags.CELL_ARENA)
