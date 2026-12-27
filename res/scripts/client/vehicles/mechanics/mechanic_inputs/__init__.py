# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_inputs/__init__.py
from __future__ import absolute_import
from typing import TYPE_CHECKING
from vehicles.mechanics.mechanic_inputs.mechanic_arl_input import AuxiliaryRocketLauncherInput
from vehicles.mechanics.mechanic_inputs.mechanic_single_input import MechanicSingleInput
if TYPE_CHECKING:
    from typing import Any, Optional, Callable
__all__ = ('createMechanicSingleInput', 'createAuxiliaryRocketLauncherInput')

def createMechanicSingleInput(component, profileName, actionName, inputCallback):
    mechanicSingleInput = MechanicSingleInput(component, profileName, actionName, inputCallback)
    component.lifeCycleEvents.lateSubscribe(mechanicSingleInput)
    return mechanicSingleInput


def createAuxiliaryRocketLauncherInput(component, switchModeProfileName, switchModeActionName, activateProfileName, activateActionName, switchModeCallback, activateCallback):
    auxiliaryRocketLauncherInput = AuxiliaryRocketLauncherInput(component, switchModeProfileName, switchModeActionName, activateProfileName, activateActionName, switchModeCallback, activateCallback)
    component.lifeCycleEvents.lateSubscribe(auxiliaryRocketLauncherInput)
    component.statesEvents.lateSubscribe(auxiliaryRocketLauncherInput)
    return auxiliaryRocketLauncherInput
