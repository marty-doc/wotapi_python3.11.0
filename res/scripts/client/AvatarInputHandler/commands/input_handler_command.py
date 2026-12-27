# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/AvatarInputHandler/commands/input_handler_command.py
from __future__ import absolute_import
import typing
from components_base.component import Component
if typing.TYPE_CHECKING:
    from typing import Any, Optional

class InputHandlerCommand(Component):

    def handleKeyEvent(self, isDown, key, mods, event=None):
        return False
