# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/SMReconAbilityEntityComponent.py
from __future__ import absolute_import
import typing
from Event import Event
from script_component.DynamicScriptComponent import DynamicScriptComponent

class SMReconAbilityEntityComponent(DynamicScriptComponent):
    onSMReconEntityCreated = Event()
    onSMReconAbilitySpottedVehicles = Event()

    def __init__(self):
        super(SMReconAbilityEntityComponent, self).__init__()
        self.onSMReconEntityCreated(self.entity.id)
        return

    def set_spottedVehiclesIDs(self, prevValues):
        if any(vehId not in set(prevValues) for vehId in self.spottedVehiclesIDs):
            self.onSMReconAbilitySpottedVehicles(self.spottedVehiclesIDs)
        return
