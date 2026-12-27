# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/ranked/ranked_qualification_rewards_battle_bonus_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model import RewardItemModel

class RankedQualificationRewardsBattleBonusModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(RankedQualificationRewardsBattleBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getBattlesCount(self):
        return self._getNumber(0)

    def setBattlesCount(self, value):
        self._setNumber(0, value)
        return

    def getBonuses(self):
        return self._getArray(1)

    def setBonuses(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getBonusesType():
        return RewardItemModel

    def _initialize(self):
        super(RankedQualificationRewardsBattleBonusModel, self)._initialize()
        self._addNumberProperty('battlesCount', 0)
        self._addArrayProperty('bonuses', Array())
        return
