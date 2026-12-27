# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_players_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from grinch.gui.impl.gen.view_models.views.battle.grinch_player_model import GrinchPlayerModel

class TeamColorEnum(Enum):
    YELLOW = 'yellow'
    BLUE = 'blue'
    MAGENTA = 'magenta'
    NEUTRAL = 'neutral'


class TeamPlayersModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(TeamPlayersModel, self).__init__(properties=properties, commands=commands)
        return

    def getPlayers(self):
        return self._getArray(0)

    def setPlayers(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getPlayersType():
        return GrinchPlayerModel

    def getTeamColor(self):
        return TeamColorEnum(self._getString(1))

    def setTeamColor(self, value):
        self._setString(1, value.value)
        return

    def _initialize(self):
        super(TeamPlayersModel, self)._initialize()
        self._addArrayProperty('players', Array())
        self._addStringProperty('teamColor', TeamColorEnum.YELLOW.value)
        return
