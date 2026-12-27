# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/AvatarInputHandler/commands/mechanic_controls/sight_pointer_control.py
from __future__ import absolute_import
import typing, CommandMapping
from AvatarInputHandler.commands.input_handler_command import InputHandlerCommand
from vehicles.mechanics.mechanic_helpers import getPlayerVehicleMechanicComponent
if typing.TYPE_CHECKING:
    from items.vehicle_mechanics_types import VehicleMechanicKey

class SightPointerActivationControl(InputHandlerCommand):

    def __init__(self, mechanic):
        self.__mechanic = mechanic
        return

    def handleKeyEvent(self, isDown, key, mods, event=None):
        if not isDown or not CommandMapping.g_instance.isFired(CommandMapping.CMD_CM_SPECIAL_ABILITY, key):
            return False
        mechanicComponent = getPlayerVehicleMechanicComponent(self.__mechanic)
        if mechanicComponent is not None:
            mechanicComponent.alternateOnState()
        return True


def createSightPointerActivationControl(mechanic, *_, **__):
    return SightPointerActivationControl(mechanic)
