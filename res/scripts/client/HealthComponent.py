# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/HealthComponent.py
from __future__ import absolute_import
from cgf_client_common.entity_dyn_components import ReplicableDynamicScriptComponent
from cgf_components_common.state_components import HealthComponentDescriptor
from cgf_script.registration import registerReplicableComponent
from Event import Event

@registerReplicableComponent
class HealthComponent(ReplicableDynamicScriptComponent, HealthComponentDescriptor):

    def __init__(self):
        super(HealthComponent, self).__init__()
        self.onHealthChanged = Event()
        return

    def set_health(self, oldHealth):
        self.onHealthChanged(oldHealth, self.health, self.maxHealth)
        return
