# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/__init__.py
from __future__ import absolute_import
from battle_modifiers_ext.modification_cache import constants_modifications, vehicle_modifications

def init():
    vehicle_modifications.init()
    constants_modifications.init()
    return
