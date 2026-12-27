# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/generic_mechanics/shell_calibration/mechanic_models.py
from __future__ import absolute_import, division
from gui.battle_control.components_states.ammo import DefaultComponentAmmoState
from gui.battle_control.components_states.ammo.constants import ShellMode
from gui.battle_control.components_states.ammo.shells import DefaultAmmoMode

class ShellCalibrationAmmoMode(DefaultAmmoMode):

    def __init__(self, calibrationShells):
        self.__calibrationShells = frozenset(calibrationShells)
        return

    def getShellMode(self, shellIntCD):
        if shellIntCD in self.__calibrationShells:
            return ShellMode.SHELL_CALIBRATION
        return ShellMode.NOT_DEFINED


class ShellCalibrationAmmoState(DefaultComponentAmmoState):

    def __init__(self, calibrationShells):
        super(ShellCalibrationAmmoState, self).__init__()
        self.__ammoMode = ShellCalibrationAmmoMode(calibrationShells)
        return

    def getAmmoMode(self):
        return self.__ammoMode
