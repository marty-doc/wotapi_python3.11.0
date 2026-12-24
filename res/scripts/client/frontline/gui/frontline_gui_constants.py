# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/frontline_gui_constants.py
from __future__ import absolute_import
from gui.limited_ui.lui_rules_storage import LUI_RULES
_LUI_RULE_ENTRY_POINT = 'EpicBattlesEntryPoint'
_LUI_RULES = [_LUI_RULE_ENTRY_POINT]

def initFLLimitedUIIDs():
    LUI_RULES.inject(_LUI_RULES)
    return
