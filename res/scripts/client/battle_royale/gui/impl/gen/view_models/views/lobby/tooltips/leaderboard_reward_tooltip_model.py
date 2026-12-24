# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py
from frameworks.wulf import Array, ViewModel
from battle_royale.gui.impl.gen.view_models.views.lobby.tooltips.reward_points_place_model import RewardPointsPlaceModel

class LeaderboardRewardTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(LeaderboardRewardTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getBattleTypes(self):
        return self._getArray(0)

    def setBattleTypes(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getBattleTypesType():
        return unicode

    def getBattleModes(self):
        return self._getArray(1)

    def setBattleModes(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getBattleModesType():
        return Array[RewardPointsPlaceModel]

    def _initialize(self):
        super(LeaderboardRewardTooltipModel, self)._initialize()
        self._addArrayProperty('battleTypes', Array())
        self._addArrayProperty('battleModes', Array())
        return
