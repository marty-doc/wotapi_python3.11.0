# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/vehicle_passenger/__init__.py
from __future__ import absolute_import
import typing
from gui.battle_control.controllers.vehicle_passenger.passenger_ctrl import VehiclePassengerController
from gui.battle_control.controllers.vehicle_passenger.passenger_interfaces import IVehiclePassengerController
from gui.battle_control.controllers.vehicle_passenger.passenger_mixins import VehiclePassengerInfoWatcher
from gui.battle_control.controllers.vehicle_passenger.passenger_wrappers import hasVehiclePassengerCtrl
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.vehicle_state_ctrl import VehicleStateController
__all__ = ('IVehiclePassengerController', 'VehiclePassengerInfoWatcher', 'hasVehiclePassengerCtrl',
           'createVehiclePassengerController')

def createVehiclePassengerController(vehStateCtrl):
    return VehiclePassengerController(vehStateCtrl)
