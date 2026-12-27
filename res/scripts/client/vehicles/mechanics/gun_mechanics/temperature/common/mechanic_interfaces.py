# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/temperature/common/mechanic_interfaces.py
from __future__ import absolute_import
from vehicles.mechanics.mechanic_states import IMechanicState

class ITemperatureComponentParams(object):

    @property
    def coolingPerSec(self):
        raise NotImplementedError
        return

    @property
    def maxTemperature(self):
        raise NotImplementedError
        return


class ITemperatureMechanicState(IMechanicState):

    @property
    def state(self):
        raise NotImplementedError
        return

    @property
    def currentTemperature(self):
        raise NotImplementedError
        return

    @property
    def maxTemperature(self):
        raise NotImplementedError
        return

    @property
    def temperatureProgress(self):
        raise NotImplementedError
        return
