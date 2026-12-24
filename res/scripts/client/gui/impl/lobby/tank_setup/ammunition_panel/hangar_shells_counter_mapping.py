# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_shells_counter_mapping.py
from account_helpers.settings_core.ServerSettingsManager import UI_STORAGE_KEYS

class ShellCounterMapping(dict):

    def __init__(self, vehicle):
        super(ShellCounterMapping, self).__init__({(vehicle.gun.isDamageMutable): (UI_STORAGE_KEYS.MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN), 
           (vehicle.gun.isNonPiercingDamage): (UI_STORAGE_KEYS.AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN)})
        return
