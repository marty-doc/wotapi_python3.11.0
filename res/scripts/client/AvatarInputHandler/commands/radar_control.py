# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/AvatarInputHandler/commands/radar_control.py
from __future__ import absolute_import
import CommandMapping
from AvatarInputHandler.commands.input_handler_command import InputHandlerCommand
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider

class RadarControl(InputHandlerCommand):
    __guiSessionProvider = dependency.descriptor(IBattleSessionProvider)

    def handleKeyEvent(self, isDown, key, mods, event=None):
        if self.__guiSessionProvider.dynamic.radar:
            if isDown and CommandMapping.g_instance.isFired(CommandMapping.CMD_CM_VEHICLE_ACTIVATE_RADAR, key):
                self.__guiSessionProvider.dynamic.radar.activateRadar()
                return True
        return False
