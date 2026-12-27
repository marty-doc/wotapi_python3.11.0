# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/__init__.py
from __future__ import absolute_import
from constants import SERVER_TICK_LENGTH, LowChargeShotReloadingState
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models import LowChargeShotPublicMechanicState
from vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events import LowChargeShotPublicStatesEvents
__all__ = ('LowChargeShotPublicMechanicState', 'LowChargeShotPublicStatesEvents', 'createLowChargeShotPublicStatesEvents')
DEFAULT_MECHANIC_STATE = LowChargeShotPublicMechanicState(LowChargeShotReloadingState.EMPTY, 0.0, 0.0)

@activateEventsContainer()
def createLowChargeShotPublicStatesEvents(component, tickInterval=SERVER_TICK_LENGTH, **_):
    return LowChargeShotPublicStatesEvents(component, tickInterval)
