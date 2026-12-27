# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/common/mechanic_models.py
from __future__ import absolute_import
import typing
from gui.shared.utils.decorators import ReprInjector
from vehicles.mechanics.common.mechanic_interfaces import IMechanicWithVariants
if typing.TYPE_CHECKING:
    from items.vehicle_mechanics_types import VehicleMechanicVariant

@ReprInjector.simple('mechanicVariant')
class MechanicParamsWithVariants(IMechanicWithVariants):

    def __init__(self, mechanicVariant):
        super(MechanicParamsWithVariants, self).__init__()
        self._mechanicVariant = mechanicVariant
        return

    @property
    def mechanicVariant(self):
        return self._mechanicVariant
