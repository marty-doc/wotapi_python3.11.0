# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/StateMachineNetworkSync.py
from __future__ import absolute_import
import CGF
from cgf_client_common.entity_dyn_components import ReplicableDynamicScriptComponent
from cgf_script.registration import registerReplicableComponent
from CgfStateMachine import StateMachineComponent

@registerReplicableComponent
class StateMachineNetworkSync(ReplicableDynamicScriptComponent):
    editorTitle = 'CGF State Machine Network Sync'


class StateMachineNetworkSyncSystem(CGF.System):
    StateMachineIterate = CGF.IterateReaction(CGF.ActiveOnly, CGF.Rw(StateMachineComponent), CGF.Ro(StateMachineNetworkSync))
    Reactions = CGF.Reactions(StateMachineIterate)

    def update(self):
        for stateMachineComponent, networkSync in self.reaction(self.StateMachineIterate):
            if networkSync.replicableStateIndex is not None:
                stateMachineComponent.replicatedActiveStateIndex = networkSync.replicableStateIndex

        return
