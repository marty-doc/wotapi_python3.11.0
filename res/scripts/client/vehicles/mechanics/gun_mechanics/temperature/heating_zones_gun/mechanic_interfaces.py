# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_interfaces.py
from __future__ import absolute_import
import typing
from vehicles.mechanics.mechanic_states import IMechanicState
if typing.TYPE_CHECKING:
    from items.components.shared_components import HeatingZonesGunParams

class IHeatingZonesGunComponentParams(object):

    @classmethod
    def fromMechanicParams(cls, params):
        raise NotImplementedError
        return

    @property
    def lowZonePercent(self):
        raise NotImplementedError
        return

    @property
    def mediumZonePercent(self):
        raise NotImplementedError
        return


class IHeatingZonesGunMechanicState(IMechanicState):

    @classmethod
    def fromComponentStatus(cls, heatingZoneState, params):
        raise NotImplementedError
        return

    @property
    def isComfortZone(self):
        raise NotImplementedError
        return

    @property
    def heatingZoneState(self):
        raise NotImplementedError
        return
