# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/last_stand_module.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import registerModule
from last_stand.cgf_components.show_event_component import LSShowEventSystem, LSShowEventComponent

@registerModule
class LastStandModeModule(object):
    name = 'Last Stand Mode Module'
    desc = 'Last Stand Core'
    group = 'Store Mode'
    systems = [
     CGF.RegisterSystem(LSShowEventSystem, domain=CGF.Domain.Client)]
    components = [
     LSShowEventComponent]
