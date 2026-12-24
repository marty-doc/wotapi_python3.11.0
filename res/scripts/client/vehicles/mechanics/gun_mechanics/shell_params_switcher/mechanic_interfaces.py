# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_interfaces.py
from __future__ import absolute_import
import typing
from vehicles.mechanics.mechanic_states import IMechanicState
if typing.TYPE_CHECKING:
    from items.components.shared_components import ShellSwitcherParams

class IShellParamsSwitcherComponentParams(object):

    @classmethod
    def fromMechanicParams(cls, params, vehIntCD):
        raise NotImplementedError
        return

    @property
    def shellSubtypes(self):
        raise NotImplementedError
        return


class IShellParamsSwitcherMechanicState(IMechanicState):

    @property
    def state(self):
        raise NotImplementedError
        return

    @property
    def baseState(self):
        raise NotImplementedError
        return

    @property
    def isActive(self):
        raise NotImplementedError
        return

    @property
    def lastActiveShotTimestamp(self):
        raise NotImplementedError
        return

    @property
    def mechanicSubtype(self):
        raise NotImplementedError
        return

    def isNoAmmo(self):
        raise NotImplementedError
        return

    def isCritState(self):
        raise NotImplementedError
        return

    def timeLeft(self):
        raise NotImplementedError
        return
