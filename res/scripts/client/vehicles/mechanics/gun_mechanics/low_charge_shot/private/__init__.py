# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/__init__.py
from __future__ import absolute_import
from constants import LowChargeShotReloadingState
from vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models import LowChargeShotMechanicState, LowChargeShotAmmoState
from vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging import LowChargeShotUILogging
__all__ = ('LowChargeShotMechanicState', 'LowChargeShotAmmoState', 'LowChargeShotUILogging')
DEFAULT_MECHANIC_STATE = LowChargeShotMechanicState(LowChargeShotReloadingState.EMPTY, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
