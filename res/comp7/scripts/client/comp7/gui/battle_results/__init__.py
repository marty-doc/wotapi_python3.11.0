# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/battle_results/__init__.py
from __future__ import absolute_import
from constants import ARENA_BONUS_TYPE
from account_helpers.AccountSettings import STATS_COMP7_SORTING, STATS_COMP7_SPECIAL_SORTING
from gui.shared.system_factory import registerBattleResultsStatsSorting
registerBattleResultsStatsSorting(ARENA_BONUS_TYPE.COMP7, STATS_COMP7_SORTING)
registerBattleResultsStatsSorting(ARENA_BONUS_TYPE.TRAINING_COMP7, STATS_COMP7_SPECIAL_SORTING)
registerBattleResultsStatsSorting(ARENA_BONUS_TYPE.TOURNAMENT_COMP7, STATS_COMP7_SPECIAL_SORTING)
