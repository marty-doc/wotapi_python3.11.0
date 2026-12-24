# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_commands/mechanic_interfaces.py
from __future__ import absolute_import
import typing
from events_containers.common.containers import IClientEventsContainer, IClientEventsContainerListener
if typing.TYPE_CHECKING:
    from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand

class IMechanicCommandsComponent(object):

    @property
    def commandsEvents(self):
        raise NotImplementedError
        return


class IMechanicCommandsEventsLogic(object):
    onMechanicCommand = None

    def processMechanicCommand(self, command):
        raise NotImplementedError
        return


class IMechanicCommandsEvents(IClientEventsContainer, IMechanicCommandsEventsLogic):
    pass


class IMechanicCommandsListenerLogic(object):

    def onMechanicCommand(self, command):
        return


class IMechanicCommandsListener(IClientEventsContainerListener, IMechanicCommandsListenerLogic):
    pass
