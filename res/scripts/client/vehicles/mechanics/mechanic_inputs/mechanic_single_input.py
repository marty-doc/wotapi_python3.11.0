# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_single_input.py
from __future__ import absolute_import
from vehicles.mechanics.mechanic_inputs.mechanic_base_input import BaseMechanicInput
from vehicles.mechanics.mechanic_inputs.mechanic_input_profile import MechanicInputProfile

class MechanicSingleInput(BaseMechanicInput):

    def __init__(self, component, profileName, actionName, inputCallback):
        super(MechanicSingleInput, self).__init__()
        self._register(MechanicInputProfile(component.entity, profileName, actionName, inputCallback))
        return
