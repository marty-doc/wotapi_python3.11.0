# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/components/component_events.py
from __future__ import absolute_import
import typing
from events_containers.common.containers import ClientEventsContainerCoreIntegration
if typing.TYPE_CHECKING:
    from events_containers.common.containers.interfaces import IClientEventsContainer

class VehicleComponentEventsCoreIntegration(ClientEventsContainerCoreIntegration):

    def __init__(self, events, component):
        self._spaceID = component.entity.spaceID
        self._vehicleID = component.entity.id
        self._slotName = component.getVehicleSlotName()
        super(VehicleComponentEventsCoreIntegration, self).__init__(events)
        return

    def _attachToEventsContainer(self, events):
        self.lateSubscribeTo(events)
        return
