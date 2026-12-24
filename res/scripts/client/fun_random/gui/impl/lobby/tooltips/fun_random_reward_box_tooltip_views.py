# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_reward_box_tooltip_views.py
from __future__ import absolute_import
from fun_random.gui.feature.util.fun_mixins import FunProgressionWatcher
from gui.impl.gen import R
from gui.impl.lobby.tooltips.additional_rewards_tooltip import AdditionalRewardsTooltip

class NearestAdditionalRewardsTooltip(AdditionalRewardsTooltip, FunProgressionWatcher):
    __slots__ = ()

    @classmethod
    def _getHeader(cls):
        progression = cls.getActiveProgression()
        if progression is None or cls.getActiveProgression().isInUnlimitedProgression:
            return R.strings.tooltips.quests.awards.nearest.header()
        else:
            return R.strings.fun_random.quests.limitedProgression.awards.nearest.header()

    @classmethod
    def _getHeaderCount(cls):
        progression = cls.getActiveProgression()
        if progression is None or progression.isInUnlimitedProgression:
            return 0
        return progression.activeStage.requiredCounter
