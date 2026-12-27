# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_column_types.py
from frameworks.wulf import ViewModel

class TeamStatsColumnTypes(ViewModel):
    __slots__ = ()
    SQUAD = 'squad'
    PLAYER = 'player'
    DAMAGE = 'damage'
    FRAG = 'frag'
    XP = 'xp'
    VEHICLE = 'tank'

    def __init__(self, properties=0, commands=0):
        super(TeamStatsColumnTypes, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(TeamStatsColumnTypes, self)._initialize()
        return
