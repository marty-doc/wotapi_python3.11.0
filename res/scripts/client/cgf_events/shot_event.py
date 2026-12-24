# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/cgf_events/shot_event.py
from __future__ import absolute_import
import CGF
from cgf_modules import game_events

def postVehicleShotEvent(entityGo, gunGO, gunIndex, shellType):
    CGF.postEvent(entityGo.spaceID, game_events.VehicleShotEvent(entityGoUuid=entityGo.uuid, gunGoUuid=gunGO.uuid, gunIndex=gunIndex, shellType=shellType))
    return
