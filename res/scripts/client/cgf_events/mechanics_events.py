# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/cgf_events/mechanics_events.py
from __future__ import absolute_import
import CGF, Vehicular

def postSightPointerSectorEvent(spaceID, entityID, slotName, targetWidth, targetDistance, targetOpacity, duration):
    CGF.postEvent(spaceID, Vehicular.VariablesChangedEvent(entityID=entityID, slotName=slotName, varValueMap={'sectorVision/length': targetDistance, 
       'sectorVision/width': targetWidth, 
       'sectorVision/opacity': targetOpacity, 
       'sectorVision/duration': duration}))
    return
