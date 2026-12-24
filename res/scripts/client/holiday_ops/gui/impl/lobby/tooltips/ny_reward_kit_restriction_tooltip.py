# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_reward_kit_restriction_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_reward_kit_restriction_tooltip_model import HoRewardKitRestrictionTooltipModel

class NyRewardKitRestrictionTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_reward_kit_restriction_tooltip())
        settings.model = HoRewardKitRestrictionTooltipModel()
        settings.args = args
        settings.kwargs = kwargs
        super(NyRewardKitRestrictionTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(NyRewardKitRestrictionTooltip, self).getViewModel()

    def _onLoading(self, count, maxCount, isLastDay, countdownTimestamp):
        super(NyRewardKitRestrictionTooltip, self)._onLoading()
        with self.viewModel.transaction() as model:
            model.setCount(count)
            model.setMaxCount(maxCount)
            model.setIsLastDay(isLastDay)
            model.setCountdownTimestamp(countdownTimestamp)
        return
