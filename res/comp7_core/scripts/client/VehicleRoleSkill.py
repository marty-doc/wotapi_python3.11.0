# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/VehicleRoleSkill.py
from __future__ import absolute_import
from helpers import fixed_dict
from script_component.DynamicScriptComponent import DynamicScriptComponent

class VehicleRoleSkill(DynamicScriptComponent):

    def set_roleEquipmentState(self, prev):
        if self._isAvatarReady:
            self.__updateRoleEquipmentState(prev)
        return

    def _onAvatarReady(self):
        self.__updateRoleEquipmentState()
        return

    def __updateRoleEquipmentState(self, previousState=None):
        from gui.shared import g_eventBus, events, EVENT_BUS_SCOPE
        ctx = {'state': (fixed_dict.getRoleEquipmentState(self.roleEquipmentState)), 
           'previousState': (fixed_dict.getRoleEquipmentState(previousState) if previousState is not None else None)}
        g_eventBus.handleEvent(events.RoleSkillEvent(events.RoleSkillEvent.STATE_CHANGED, ctx), scope=EVENT_BUS_SCOPE.BATTLE)
        return
