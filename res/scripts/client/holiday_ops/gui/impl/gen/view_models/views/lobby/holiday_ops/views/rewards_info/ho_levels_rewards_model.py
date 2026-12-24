# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/rewards_info/ho_levels_rewards_model.py
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_rewards_renderer_model import HoRewardsRendererModel

class HoLevelsRewardsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoLevelsRewardsModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def rewardRenderers(self):
        return self._getViewModel(0)

    @staticmethod
    def getRewardRenderersType():
        return HoRewardsRendererModel

    def _initialize(self):
        super(HoLevelsRewardsModel, self)._initialize()
        self._addViewModelProperty('rewardRenderers', UserListModel())
        return
