# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_modifiers/scripts/common/BattleModifiersPersonalityCommon.py
from __future__ import absolute_import
import extension_rules, battle_modifiers_ext

def preInit():
    extension_rules.init()
    battle_modifiers_ext.init()
    return
