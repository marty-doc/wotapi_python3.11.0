# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/battle_results/__init__.py
from __future__ import absolute_import
from constants import ARENA_BONUS_TYPE
from battle_royale.gui.battle_results.composer import BattleRoyaleStatsComposer

def registerBRBattleResultsComposer():
    from gui.shared.system_factory import registerBattleResultStatsCtrl
    for arenaBonusType in ARENA_BONUS_TYPE.BATTLE_ROYALE_RANGE:
        registerBattleResultStatsCtrl(arenaBonusType, BattleRoyaleStatsComposer)

    return
