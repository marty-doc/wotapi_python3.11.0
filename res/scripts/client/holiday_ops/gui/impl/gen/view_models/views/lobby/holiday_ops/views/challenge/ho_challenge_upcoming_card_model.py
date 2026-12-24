# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_challenge_upcoming_card_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.challenge_reward_item_model import ChallengeRewardItemModel

class HoChallengeUpcomingCardModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoChallengeUpcomingCardModel, self).__init__(properties=properties, commands=commands)
        return

    def getSingleMissionRewards(self):
        return self._getArray(0)

    def setSingleMissionRewards(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getSingleMissionRewardsType():
        return ChallengeRewardItemModel

    def getFullMissionRewards(self):
        return self._getArray(1)

    def setFullMissionRewards(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getFullMissionRewardsType():
        return ChallengeRewardItemModel

    def _initialize(self):
        super(HoChallengeUpcomingCardModel, self)._initialize()
        self._addArrayProperty('singleMissionRewards', Array())
        self._addArrayProperty('fullMissionRewards', Array())
        return
