# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_interfaces.py
from __future__ import absolute_import
import typing
from vehicles.mechanics.gun_mechanics.temperature.common import ITemperatureComponentParams, ITemperatureMechanicState
if typing.TYPE_CHECKING:
    from items.components.shared_components import TemperatureGunParams

class ITemperatureGunComponentParamsLogic(object):

    @classmethod
    def fromMechanicParams(cls, params):
        raise NotImplementedError
        return

    @property
    def coolingDelay(self):
        raise NotImplementedError
        return


class ITemperatureGunComponentParams(ITemperatureComponentParams, ITemperatureGunComponentParamsLogic):
    pass


class ITemperatureGunMechanicStateLogic(object):

    @classmethod
    def fromComponentStatus(cls, status, params):
        raise NotImplementedError
        return

    def getCoolingTime(self, targetTemperature):
        raise NotImplementedError
        return


class ITemperatureGunMechanicState(ITemperatureMechanicState, ITemperatureGunMechanicStateLogic):
    pass
