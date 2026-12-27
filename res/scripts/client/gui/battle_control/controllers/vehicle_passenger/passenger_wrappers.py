# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py
from __future__ import absolute_import
import operator, typing
from functools import wraps
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.vehicle_passenger.passenger_interfaces import IVehiclePassengerWatcher

def hasVehiclePassengerCtrl(ctrlName='passengerCtrl', defReturn=None, abortAction=None):

    def decorator(method):

        @wraps(method)
        def wrapper(passengerInfoWatcher, *args, **kwargs):
            passengerCtrl = passengerInfoWatcher.getVehiclePassengerCtrl()
            if passengerCtrl is not None:
                kwargs[ctrlName] = passengerCtrl
                return method(passengerInfoWatcher, *args, **kwargs)
            else:
                if abortAction is not None:
                    return operator.methodcaller(abortAction)(passengerInfoWatcher)
                return defReturn

        return wrapper

    return decorator
