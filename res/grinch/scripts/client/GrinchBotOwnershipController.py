# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/GrinchBotOwnershipController.py
from __future__ import absolute_import
from script_component.DynamicScriptComponent import DynamicScriptComponent

class GrinchBotOwnershipController(DynamicScriptComponent):

    def _onAvatarReady(self):
        super(GrinchBotOwnershipController, self)._onAvatarReady()
        self._sendOwnershipStateChangedEvent()
        return

    def set_slavesLimit(self, _):
        self._sendOwnershipStateChangedEvent()
        return

    def set_slaves(self, _):
        self._sendOwnershipStateChangedEvent()
        return

    @property
    def slavesCount(self):
        if self.slaves:
            return len(self.slaves)
        return 0

    def _sendOwnershipStateChangedEvent(self):
        from grinch.gui.shared.events import BotOwnershipEvent
        from gui.shared import g_eventBus, EVENT_BUS_SCOPE
        if self.entity.isPlayerVehicle:
            g_eventBus.handleEvent(BotOwnershipEvent(BotOwnershipEvent.OWNERSHIP_STATE_CHANGED, slavesLimit=self.slavesLimit, slavesCount=self.slavesCount), scope=EVENT_BUS_SCOPE.BATTLE)
        return
