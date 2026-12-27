# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/__init__.py
from __future__ import absolute_import
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces import IWheeledDashListenerLogic, IWheeledDashEvents
from vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events import WheeledDashMiscEvents
__all__ = ('IWheeledDashListenerLogic', 'IWheeledDashEvents', 'createWheeledDashMiscEvents')

@activateEventsContainer()
def createWheeledDashMiscEvents():
    return WheeledDashMiscEvents()
