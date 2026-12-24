# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/vehicle_mechanics/low_charge_shot/constants.py
from __future__ import absolute_import
from enum import Enum
FEATURE_LOW_CHARGE_SHOT = 'low_charge_shot'
LOW_CHARGE_SHOT_SCREEN = 'battle_gui'

class LowChargeShotItems(str, Enum):
    AIMING_CIRCLE = 'aiming_circle'
