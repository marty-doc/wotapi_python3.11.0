# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client_common/vehicle_appearance/constants.py
from __future__ import absolute_import
import enum
DEFAULT_STICKERS_ALPHA = 1.0
PERIODIC_UPDATE_TIME = 0.25
DIRT_UPDATE_MIN_TIME = 0.05

class AppearanceState(enum.IntEnum):
    CREATED = 0
    CONSTRUCTED = 1
    COMPONENTS_CREATED = 2
    ACTIVATED = 3
    DEACTIVATED = 4
    DESTROYED = 5
