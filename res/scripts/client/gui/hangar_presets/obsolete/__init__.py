# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/hangar_presets/obsolete/__init__.py
from gui.hangar_presets.obsolete.hangar_presets_reader import DefaultPresetReader, SpecBattlePresetReader
from gui.shared.system_factory import registerHangarPresetsReader
registerHangarPresetsReader(DefaultPresetReader)
registerHangarPresetsReader(SpecBattlePresetReader)
