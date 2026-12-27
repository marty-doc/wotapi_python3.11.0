# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/battle_results/__init__.py
from __future__ import absolute_import
from account_helpers.AccountSettings import STATS_REGULAR_SORTING
from constants import ARENA_BONUS_TYPE
from gui.shared.system_factory import registerBattleResultsStatsSorting
registerBattleResultsStatsSorting(ARENA_BONUS_TYPE.EPIC_BATTLE, STATS_REGULAR_SORTING)
