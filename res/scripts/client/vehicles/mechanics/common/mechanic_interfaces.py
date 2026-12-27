# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/common/mechanic_interfaces.py
from __future__ import absolute_import
import typing
from vehicles.components.component_interfaces import IVehicleSlotComponent
if typing.TYPE_CHECKING:
    from items.vehicle_mechanics_types import VehicleMechanicVariant, VehicleMechanicKey

class IMechanicComponentLogic(object):

    @property
    def isValid(self):
        raise NotImplementedError
        return

    @property
    def vehicleMechanicKey(self):
        raise NotImplementedError
        return


class IMechanicComponent(IVehicleSlotComponent, IMechanicComponentLogic):
    pass


class IMechanicWithVariants(object):

    @property
    def mechanicVariant(self):
        raise NotImplementedError
        return
