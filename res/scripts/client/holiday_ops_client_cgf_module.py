# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops_client_cgf_module.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import registerModule
from holiday_ops.cgf_components.lobby_customization_components import LobbyCustomizableObjectsSystem, NySlotComponent, HangEffectsOwner, GraphicsPreferenceComponent, NyToyInfoComponent, AppearanceDelayComponent

@registerModule
class HolidayOpsModule(object):
    name = 'HolidayOps Module'
    desc = 'All systems for HolidayOps'
    group = 'HolidayOps'
    systems = [
     CGF.RegisterSystem(LobbyCustomizableObjectsSystem, domain=CGF.Domain.ClientEditor)]
    components = [
     NySlotComponent, 
     HangEffectsOwner, 
     GraphicsPreferenceComponent, 
     NyToyInfoComponent, 
     AppearanceDelayComponent]
