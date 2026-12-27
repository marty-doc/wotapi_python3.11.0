# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/avatar_input_handler/commands/ability_binder.py
from __future__ import absolute_import
import BigWorld, Keys, CommandMapping
from AvatarInputHandler.commands.input_handler_command import InputHandlerCommand
from grinch.gui.grinch_gui_constants import ABILITY_COMMANDS
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider

class AbilityBinderCommand(InputHandlerCommand):
    guiSessionProvider = dependency.descriptor(IBattleSessionProvider)

    def handleKeyEvent(self, isDown, key, mods, event=None):
        if not isDown or not CommandMapping.g_instance.isFiredList(ABILITY_COMMANDS, key):
            return False
        if mods or BigWorld.isKeyDown(Keys.KEY_CAPSLOCK):
            return False
        ammoCtrl = self.guiSessionProvider.shared.ammo
        if ammoCtrl:
            ammoCtrl.handleAmmoChoice(key)
            return True
        return False
