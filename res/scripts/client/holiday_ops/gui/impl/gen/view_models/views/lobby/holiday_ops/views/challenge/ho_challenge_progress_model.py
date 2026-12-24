# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_challenge_progress_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.progress_reward_item_model import ProgressRewardItemModel

class HoChallengeProgressModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoChallengeProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getRewardLevel(self):
        return self._getNumber(0)

    def setRewardLevel(self, value):
        self._setNumber(0, value)
        return

    def getRewards(self):
        return self._getArray(1)

    def setRewards(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getRewardsType():
        return ProgressRewardItemModel

    def _initialize(self):
        super(HoChallengeProgressModel, self)._initialize()
        self._addNumberProperty('rewardLevel', 0)
        self._addArrayProperty('rewards', Array())
        return
