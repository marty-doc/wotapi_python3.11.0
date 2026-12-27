# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_compensation_tooltip_model.py
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel
from gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model import RewardItemModel

class RewardCompensationTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(RewardCompensationTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def initialReward(self):
        return self._getViewModel(0)

    @staticmethod
    def getInitialRewardType():
        return RewardItemModel

    @property
    def compensationReward(self):
        return self._getViewModel(1)

    @staticmethod
    def getCompensationRewardType():
        return RewardItemModel

    def _initialize(self):
        super(RewardCompensationTooltipModel, self)._initialize()
        self._addViewModelProperty('initialReward', UserListModel())
        self._addViewModelProperty('compensationReward', UserListModel())
        return
