# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/__init__.py
from __future__ import absolute_import
from comp7_core.gui import comp7_core_constants
from gui.battle_control import battle_constants
from gui.prb_control.prb_utils import initBattleCtrlIDs

def _initBattleCtrlIDs(personality):
    for attr in comp7_core_constants.BATTLE_CTRL_ID.getExtraAttrs():
        if hasattr(battle_constants.BATTLE_CTRL_ID, attr):
            return

    initBattleCtrlIDs(comp7_core_constants, personality)
    return


def initCoreGuiTypes(personality):
    _initBattleCtrlIDs(personality)
    return
