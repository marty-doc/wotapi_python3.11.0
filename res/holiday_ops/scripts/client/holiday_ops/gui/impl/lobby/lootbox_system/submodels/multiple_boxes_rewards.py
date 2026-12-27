# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/submodels/multiple_boxes_rewards.py
from __future__ import absolute_import
from gui.impl.lobby.lootbox_system.base.submodels.multiple_boxes_rewards import MultipleBoxesRewards as BaseMultipleBoxesRewards
from holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers import getHolidayOpsLootBoxesBonusPacker
from holiday_ops.gui.impl.lobby.lootbox_system.decorators import createHOTooltipContentDecorator

class MultipleBoxesRewards(BaseMultipleBoxesRewards):

    def _getBonusPacker(self):
        return getHolidayOpsLootBoxesBonusPacker(self.__eventName)

    @createHOTooltipContentDecorator()
    def createToolTipContent(self, event, contentID):
        return super(MultipleBoxesRewards, self).createToolTipContent(event, contentID)
