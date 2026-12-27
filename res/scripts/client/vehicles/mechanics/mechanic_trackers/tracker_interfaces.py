# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py
from __future__ import absolute_import
import typing
from events_containers.common.containers import IClientEventsContainer, IClientEventsContainerListener
from vehicles.entities.vehicle_trackers import IVehicleEntityTrackerListenerLogic
if typing.TYPE_CHECKING:
    from items.vehicle_mechanics_types import VehicleMechanicKey

class IVehicleMechanicsTrackerLogic(IVehicleEntityTrackerListenerLogic):
    onMechanicComponentCatching = None
    onMechanicComponentReleasing = None
    onMechanicComponentsUpdate = None

    @property
    def trackedComponents(self):
        raise NotImplementedError
        return

    def getTrackedComponent(self, mechanic):
        raise NotImplementedError
        return


class IVehicleMechanicsTracker(IClientEventsContainer, IVehicleMechanicsTrackerLogic):
    pass


class IVehicleMechanicsTrackerListenerLogic(object):

    def onMechanicComponentCatching(self, component):
        return

    def onMechanicComponentReleasing(self, component):
        return

    def onMechanicComponentsUpdate(self, components):
        return


class IVehicleMechanicsTrackerListener(IClientEventsContainerListener, IVehicleMechanicsTrackerListenerLogic):
    pass
