# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/constants/__init__.py
from __future__ import absolute_import
import BigWorld
from helpers import isPlayerAvatar

def invalidateVehicleMarkerState(entity, vehData, markerData, state, stateCallBack):
    attachedVehicle = BigWorld.player().getVehicleAttached()
    if attachedVehicle is None:
        return
    else:
        if entity.id == BigWorld.player().getObservedVehicleID() and vehData is not None:
            entity.guiSessionProvider.invalidateVehicleState(state, vehData)
        if not entity.isPlayerVehicle:
            ctrl = entity.guiSessionProvider.shared.feedback
            if ctrl is not None:
                call = getattr(ctrl, stateCallBack)
                call(entity.id, markerData)
        return


def isAvatarReady():
    return isPlayerAvatar() and BigWorld.player().userSeesWorld()
