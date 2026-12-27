# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/AvatarInputHandler/commands/dev_commands_control.py
from __future__ import absolute_import
import BigWorld, Keys
from constants import HAS_DEV_RESOURCES, IS_DEVELOPMENT
from AvatarInputHandler.commands.input_handler_command import InputHandlerCommand

class DevCommandsControl(InputHandlerCommand):

    def handleKeyEvent(self, isDown, key, mods, event=None):
        if BigWorld.isKeyDown(Keys.KEY_CAPSLOCK) and isDown and HAS_DEV_RESOURCES:
            avatar = BigWorld.player()
            if key == Keys.KEY_X:
                avatar.base.setDevelopmentFeature(0, 'reload_mechanics', 0, '')
                return False
        return False


def createDevCommandsControl():
    if IS_DEVELOPMENT:
        return DevCommandsControl()
    return InputHandlerCommand()
