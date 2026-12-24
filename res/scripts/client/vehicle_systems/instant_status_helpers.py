# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicle_systems/instant_status_helpers.py
from __future__ import absolute_import
import CGF, InstantStatuses

def invokeInstantStatusForVehicle(vehicle, instantStatusType):
    gameObject = vehicle.appearance.gameObject
    instantStatus = gameObject.findWrite(instantStatusType)
    if not instantStatus:
        queue = CGF.CommandQueue(gameObject.spaceID)
        queue.createComponent(gameObject, instantStatusType)
    else:
        instantStatus.addNextDone()
    return


def invokeShotsDoneStatus(vehicle):
    invokeInstantStatusForVehicle(vehicle, InstantStatuses.ShotsDoneComponent)
    return
