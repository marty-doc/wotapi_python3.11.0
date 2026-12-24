# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/claim_rewards_model.py
from frameworks.wulf import ViewModel

class ClaimRewardsModel(ViewModel):
    __slots__ = ('onGoToRewardSelection', )

    def __init__(self, properties=2, commands=1):
        super(ClaimRewardsModel, self).__init__(properties=properties, commands=commands)
        return

    def getRewardsCount(self):
        return self._getNumber(0)

    def setRewardsCount(self, value):
        self._setNumber(0, value)
        return

    def getIsDisabled(self):
        return self._getBool(1)

    def setIsDisabled(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(ClaimRewardsModel, self)._initialize()
        self._addNumberProperty('rewardsCount', 0)
        self._addBoolProperty('isDisabled', False)
        self.onGoToRewardSelection = self._addCommand('onGoToRewardSelection')
        return
