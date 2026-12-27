# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/messenger/formatters/__init__.py
from __future__ import absolute_import
from fun_random_common.fun_constants import ARENA_GUI_TYPE
from fun_random.gui.shared.fun_system_factory import registerBattleResultsMessageSubFormatter
from fun_random.messenger.formatters.battle_results_formatters import FunRandomBattleResultsSubFormatter
registerBattleResultsMessageSubFormatter(ARENA_GUI_TYPE.FUN_RANDOM, FunRandomBattleResultsSubFormatter)
