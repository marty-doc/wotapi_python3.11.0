# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_trackers/__init__.py
from __future__ import absolute_import
import typing
from vehicles.mechanics.mechanic_trackers.tracker_events import VehicleMechanicsTracker
from vehicles.mechanics.mechanic_trackers.tracker_interfaces import IVehicleMechanicsTracker, IVehicleMechanicsTrackerListener, IVehicleMechanicsTrackerListenerLogic
if typing.TYPE_CHECKING:
    from items.vehicle_mechanics_types import VehicleMechanicKey
__all__ = ('IVehicleMechanicsTracker', 'IVehicleMechanicsTrackerListener', 'IVehicleMechanicsTrackerListenerLogic',
           'createVehicleMechanicsTracker')

def createVehicleMechanicsTracker(trackedMechanics):
    return VehicleMechanicsTracker(trackedMechanics)
