# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_interfaces.py
from __future__ import absolute_import
import typing
from vehicles.mechanics.common.mechanic_interfaces import IMechanicWithVariants
from vehicles.mechanics.mechanic_states import IMechanicState
if typing.TYPE_CHECKING:
    from items.components.shared_components import SpecBoostModeParams

class ISpecBoostModeMechanicParams(IMechanicWithVariants):

    @classmethod
    def fromMechanicParams(cls, params):
        raise NotImplementedError
        return


class ISpecBoostModeMechanicState(IMechanicState):

    @classmethod
    def fromComponentStatus(cls, status):
        raise NotImplementedError
        return

    @property
    def progress(self):
        raise NotImplementedError
        return

    @property
    def timeLeft(self):
        raise NotImplementedError
        return

    @property
    def state(self):
        raise NotImplementedError
        return
