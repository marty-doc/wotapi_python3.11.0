# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_interfaces.py
from __future__ import absolute_import
import typing
from gui.battle_control.controllers.interfaces import IBattleController
if typing.TYPE_CHECKING:
    from Event import LateEvent, Event

class IVehiclePassengerWatcher(object):

    @classmethod
    def getVehiclePassengerCtrl(cls):
        raise NotImplementedError
        return


class IVehiclePassengerController(IBattleController):
    onVehiclePassengerUpdating = None
    onVehiclePassengerUpdate = None

    @property
    def isCurrentPlayerVehicle(self):
        raise NotImplementedError
        return

    @property
    def isCurrentVehicleAlive(self):
        raise NotImplementedError
        return

    @property
    def isCurrentVehicleFPV(self):
        raise NotImplementedError
        return

    @property
    def currentVehicleID(self):
        raise NotImplementedError
        return

    @property
    def playerVehicleID(self):
        raise NotImplementedError
        return

    def setPlayerVehicle(self, vehicleID):
        raise NotImplementedError
        return
