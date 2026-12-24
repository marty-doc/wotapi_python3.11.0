# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_control/oit_availability_controller.py
from __future__ import absolute_import
import BigWorld
from PlayerEvents import g_playerEvents
from config_schemas.oit_availability import oitAvailabilitySchema
from skeletons.gui.game_control import IOitAvailabilityController

class OitAvailabilityController(IOitAvailabilityController):

    def init(self):
        g_playerEvents.onConfigModelUpdated += self._onConfigModelUpdated
        return

    def fini(self):
        g_playerEvents.onConfigModelUpdated -= self._onConfigModelUpdated
        return

    def onAccountBecomePlayer(self):
        self._pushToEngine()
        return

    def onAvatarBecomePlayer(self):
        self._pushToEngine()
        return

    def isOitEnabledForPreset(self, qualityLevel):
        return BigWorld.isOitEnabledForPreset(qualityLevel)

    def _onConfigModelUpdated(self, gpKey):
        if oitAvailabilitySchema.gpKey == gpKey:
            self._pushToEngine()
        return

    def _pushToEngine(self):
        config = oitAvailabilitySchema.getModel()
        if config is not None:
            BigWorld.configureOitPresets(config.min, config.low, config.medium, config.high, config.ultra)
        return
