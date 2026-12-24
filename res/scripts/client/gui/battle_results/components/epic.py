# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_results/components/epic.py
from constants import ARENA_BONUS_TYPE
from frontline.gui.frontline_helpers import FLBattleTypeDescription
from gui.battle_results.components import base
from gui.impl import backport
from gui.impl.gen import R

class BattleModificationItem(base.StatsItem):
    __slots__ = ()
    arenaBonusTypes = [ARENA_BONUS_TYPE.EPIC_BATTLE, ARENA_BONUS_TYPE.EPIC_BATTLE_TRAINING]

    def _convert(self, record, reusable):
        if reusable.common.arenaBonusType in self.arenaBonusTypes:
            return FLBattleTypeDescription.getBattleTypeIconPath(record['personal']['avatar'].get('reservesModifier'), 'c_18x18')
        return ''


class StrBattleModificationItem(BattleModificationItem):

    def _convert(self, record, reusable):
        if reusable.common.arenaBonusType in self.arenaBonusTypes:
            return backport.text(R.strings.fl_common.battleType.postBattle.title(), name=FLBattleTypeDescription.getTitle(record['personal']['avatar'].get('reservesModifier')))
        return ''
