# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/random/pre_queue/vehicles_watcher.py
from constants import BATTLE_MODE_VEH_TAGS_EXCEPT_REGULAR
from gui.prb_control.entities.base.pre_queue.vehicles_watcher import BaseVehiclesWatcher

class RegularVehiclesWatcher(BaseVehiclesWatcher):
    _BATTLE_MODE_VEHICLE_TAGS = BATTLE_MODE_VEH_TAGS_EXCEPT_REGULAR
