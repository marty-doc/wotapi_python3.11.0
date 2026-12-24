# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/battle_pass_in_progress_tooltip.py
from __future__ import absolute_import
from gui.impl.gen import R
from gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view import BattlePassInProgressTooltipView

class LSBattlePassInProgressTooltipView(BattlePassInProgressTooltipView):
    LAYOUT_ID = R.views.last_stand.mono.lobby.tooltips.battle_pass_tooltip()

    def _hasRewardPoints(self):
        return False
