# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_challenge_completed_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.progress_reward_item_model import ProgressRewardItemModel

class HoChallengeCompletedModel(ViewModel):
    __slots__ = ('onStylePreview', )

    def __init__(self, properties=2, commands=1):
        super(HoChallengeCompletedModel, self).__init__(properties=properties, commands=commands)
        return

    def getDiscountRewards(self):
        return self._getArray(0)

    def setDiscountRewards(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getDiscountRewardsType():
        return ProgressRewardItemModel

    def getRemainingRewards(self):
        return self._getArray(1)

    def setRemainingRewards(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getRemainingRewardsType():
        return ProgressRewardItemModel

    def _initialize(self):
        super(HoChallengeCompletedModel, self)._initialize()
        self._addArrayProperty('discountRewards', Array())
        self._addArrayProperty('remainingRewards', Array())
        self.onStylePreview = self._addCommand('onStylePreview')
        return
