# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/components_states/ammo/interfaces.py
from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from gui.battle_control.components_states.ammo.constants import AmmoShootPossibility, ActiveAmmoMode, ShellMode

class IComponentAmmoState(object):

    def isReloadingBlocked(self):
        raise NotImplementedError
        return

    def canChangeVehicleSetting(self, code):
        raise NotImplementedError
        return

    def canShootValidation(self):
        raise NotImplementedError
        return

    def getShotsAmount(self):
        raise NotImplementedError
        return

    def getShootPossibility(self, currentShells):
        raise NotImplementedError
        return

    def getSpecialReloadMessage(self):
        raise NotImplementedError
        return

    def getAmmoMode(self):
        raise NotImplementedError
        return

    def getShellReloadTimes(self, currShell, shellChangeTime, shells):
        raise NotImplementedError
        return


class IAmmoMode(object):

    def getActiveMode(self):
        raise NotImplementedError
        return

    def getModifiedShells(self):
        raise NotImplementedError
        return

    def getShellMode(self, shellIntCD):
        raise NotImplementedError
        return
