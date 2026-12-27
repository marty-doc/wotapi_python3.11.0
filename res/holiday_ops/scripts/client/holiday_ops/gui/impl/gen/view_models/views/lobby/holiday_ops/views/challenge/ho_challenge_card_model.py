# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_challenge_card_model.py
from enum import IntEnum
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.challenge_mission_model import ChallengeMissionModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.challenge_reward_item_model import ChallengeRewardItemModel

class CardState(IntEnum):
    ACTIVE = 0
    INPROGRESS = 1
    COMPLETED = 2
    JUSTCOMPLETED = 3


class HoChallengeCardModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(HoChallengeCardModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return CardState(self._getNumber(0))

    def setState(self, value):
        self._setNumber(0, value.value)
        return

    def getIsVisited(self):
        return self._getBool(1)

    def setIsVisited(self, value):
        self._setBool(1, value)
        return

    def getToken(self):
        return self._getString(2)

    def setToken(self, value):
        self._setString(2, value)
        return

    def getMissions(self):
        return self._getArray(3)

    def setMissions(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getMissionsType():
        return ChallengeMissionModel

    def getSingleMissionRewards(self):
        return self._getArray(4)

    def setSingleMissionRewards(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getSingleMissionRewardsType():
        return ChallengeRewardItemModel

    def getFullMissionRewards(self):
        return self._getArray(5)

    def setFullMissionRewards(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getFullMissionRewardsType():
        return ChallengeRewardItemModel

    def _initialize(self):
        super(HoChallengeCardModel, self)._initialize()
        self._addNumberProperty('state')
        self._addBoolProperty('isVisited', False)
        self._addStringProperty('token', '')
        self._addArrayProperty('missions', Array())
        self._addArrayProperty('singleMissionRewards', Array())
        self._addArrayProperty('fullMissionRewards', Array())
        return
