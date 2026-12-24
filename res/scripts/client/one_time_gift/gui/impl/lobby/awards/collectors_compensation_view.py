# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/awards/collectors_compensation_view.py
from __future__ import absolute_import
from gui.impl.gen import R
from gui.impl.lobby.common.view_helpers import packBonusModelAndTooltipData
from helpers import dependency
from one_time_gift.gui.impl.gen.view_models.views.lobby.one_time_gift_view_model import MainViews
from one_time_gift.gui.impl.gen.view_models.views.lobby.one_time_gift_reward_view_model import RewardType
from one_time_gift.gui.impl.lobby.awards.packers import getOTGMixedRewardsBonusPacker, composeBonuses
from one_time_gift.gui.impl.lobby.awards.base_reward_view import BaseRewardView
from one_time_gift.skeletons.gui.game_control import IOneTimeGiftController

class CollectorsCompensationView(BaseRewardView):
    __oneTimeGiftController = dependency.descriptor(IOneTimeGiftController)
    _REWARD_TYPE = RewardType.COLLECTORS_COMPENSATION_REWARD

    @property
    def viewId(self):
        return MainViews.COLLECTORS_COMPENSATION_REWARD

    def _composeRewards(self, bonuses):
        return composeBonuses(bonuses)

    def _setResources(self, vm):
        locales = R.strings.one_time_gift.awards.collectorsCompensation
        if not self.__oneTimeGiftController.isAdditionalRewardReceived():
            submit = locales.button.moreRewards
        else:
            submit = locales.button.affirmative
        vm.setDefaultButtonTitle(submit())
        vm.setBackground(R.images.gui.maps.icons.achievements.bg_summary())
        return

    def _setRewards(self, vm, rewards):
        packBonusModelAndTooltipData(rewards, vm.mainRewards, self._tooltipItems, packer=getOTGMixedRewardsBonusPacker())
        return
