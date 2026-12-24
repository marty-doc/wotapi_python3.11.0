# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/__init__.py
from __future__ import absolute_import
import typing
from constants import SERVER_TICK_LENGTH
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events import BustleFeedStatesEvents
from vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models import BustleFeedComponentParams, BustleFeedState, BustleFeedAmmoState, BustleFeedAmmoMode
if typing.TYPE_CHECKING:
    from vehicles.mechanics.mechanic_states.mechanic_interfaces import IMechanicStatesComponent
__all__ = ('BustleFeedStatesEvents', 'BustleFeedComponentParams', 'BustleFeedState',
           'BustleFeedAmmoState', 'BustleFeedAmmoMode', 'DEFAULT_BUSTLE_FEED_PARAMS',
           'createBustleFeedStatesEvents')
DEFAULT_BUSTLE_FEED_PARAMS = BustleFeedComponentParams(0, (), 1.0)

@activateEventsContainer()
def createBustleFeedStatesEvents(component, tickInterval=SERVER_TICK_LENGTH, **_):
    return BustleFeedStatesEvents(component, tickInterval)
