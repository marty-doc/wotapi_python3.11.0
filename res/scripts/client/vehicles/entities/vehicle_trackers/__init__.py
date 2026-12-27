# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/entities/vehicle_trackers/__init__.py
from __future__ import absolute_import
from constants import UNKNOWN_VEHICLE_ID
from vehicles.entities.vehicle_trackers.events import VehicleEntityTracker
from vehicles.entities.vehicle_trackers.interfaces import IVehicleEntityTracker, IVehicleEntityTrackerListener, IVehicleEntityTrackerListenerLogic
__all__ = ('IVehicleEntityTracker', 'IVehicleEntityTrackerListener', 'IVehicleEntityTrackerListenerLogic',
           'createVehicleEntityTracker')

def createVehicleEntityTracker(vehicleID=UNKNOWN_VEHICLE_ID):
    return VehicleEntityTracker(vehicleID)
