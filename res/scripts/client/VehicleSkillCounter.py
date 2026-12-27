# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/VehicleSkillCounter.py
from __future__ import absolute_import
from script_component.DynamicScriptComponent import DynamicScriptComponent

class VehicleSkillCounter(DynamicScriptComponent):

    def set_counterValue(self, prev):
        if self._isAvatarReady:
            self.__updateCounter()
        return

    def _onAvatarReady(self):
        self.__updateCounter()
        return

    def __updateCounter(self):
        from gui.shared import g_eventBus, events, EVENT_BUS_SCOPE
        g_eventBus.handleEvent(events.RoleSkillEvent(events.RoleSkillEvent.COUNTER_CHANGED, {'value': (self.counterValue)}), scope=EVENT_BUS_SCOPE.BATTLE)
        return
