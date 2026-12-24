# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/hangar_presets/__init__.py
from __future__ import absolute_import
from grinch_common.grinch_constants import QUEUE_TYPE
from grinch.gui.hangar_presets.grinch_hangar_presets_reader import GrinchPresetsReader
from grinch.gui.hangar_presets.grinch_hangar_presets_getter import GrinchPresetsGetter
from gui.shared.system_factory import registerHangarPresetsReader, registerHangarDynamicGuiProvider

def registerGrinchHangarPresets():
    registerHangarPresetsReader(GrinchPresetsReader)
    registerHangarDynamicGuiProvider(QUEUE_TYPE.GRINCH, GrinchPresetsGetter)
    return
