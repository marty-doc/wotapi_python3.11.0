# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/hangar_presets/frontline_presets_reader.py
from __future__ import absolute_import
from gui.hangar_presets.obsolete.hangar_presets_reader import DefaultPresetReader

class FrontlinePresetsReader(DefaultPresetReader):
    _CONFIG_PATH = 'frontline/gui/configs/frontline_hangar_gui_presets.xml'

    @staticmethod
    def isDefault():
        return False
