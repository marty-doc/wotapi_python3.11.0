# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_commands/__init__.py
from __future__ import absolute_import
import typing
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.mechanic_commands.mechanic_events import MechanicCommandsEvents
from vehicles.mechanics.mechanic_commands.mechanic_interfaces import IMechanicCommandsComponent, IMechanicCommandsEvents, IMechanicCommandsListener, IMechanicCommandsListenerLogic
__all__ = ('IMechanicCommandsComponent', 'IMechanicCommandsEvents', 'IMechanicCommandsListener',
           'IMechanicCommandsListenerLogic', 'MechanicCommandsEvents', 'createMechanicCommandsEvents')

@activateEventsContainer()
def createMechanicCommandsEvents(component, **_):
    return MechanicCommandsEvents(component)
