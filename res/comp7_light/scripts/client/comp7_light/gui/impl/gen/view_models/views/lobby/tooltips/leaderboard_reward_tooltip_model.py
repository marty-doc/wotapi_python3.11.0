# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class State(Enum):
    INPROGRESS = 'inProgress'
    COMPLETED = 'completed'
    SIMPLIFIED = 'simplified'


class LeaderboardRewardTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(LeaderboardRewardTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return State(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getSeasonEndTimestamp(self):
        return self._getNumber(1)

    def setSeasonEndTimestamp(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(LeaderboardRewardTooltipModel, self)._initialize()
        self._addStringProperty('state')
        self._addNumberProperty('seasonEndTimestamp', 0)
        return
