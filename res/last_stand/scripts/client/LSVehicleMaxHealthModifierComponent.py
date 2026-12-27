# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/LSVehicleMaxHealthModifierComponent.py
from __future__ import absolute_import
from gui.battle_control.battle_constants import VEHICLE_VIEW_STATE
from skeletons.gui.battle_session import IBattleSessionProvider
from helpers import dependency
from script_component.DynamicScriptComponent import DynamicScriptComponent

class LSVehicleMaxHealthModifierComponent(DynamicScriptComponent):
    guiSessionProvider = dependency.descriptor(IBattleSessionProvider)

    def set_maxHealth(self, _):
        self.guiSessionProvider.invalidateVehicleState(VEHICLE_VIEW_STATE.LS_MAX_HEALTH, self.entity.maxHealth, self.entity.id)
        self.guiSessionProvider.invalidateVehicleState(VEHICLE_VIEW_STATE.HEALTH, self.entity.health, self.entity.id)
        return
