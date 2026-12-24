# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/otg_equipment_set_tooltip_view.py
from __future__ import absolute_import
from gui.impl.gen import R
from gui.impl.lobby.tooltips.additional_rewards_tooltip import AdditionalRewardsTooltip

class OTGEquipmentSetTooltipView(AdditionalRewardsTooltip):

    @classmethod
    def _getHeader(cls):
        return R.strings.one_time_gift.equipmentSet.tooltip.header()
