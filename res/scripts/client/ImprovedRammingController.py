# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/ImprovedRammingController.py
from __future__ import absolute_import
from gui.shared.utils.decorators import ReprInjector
from items.vehicle_mechanics_types import VehicleMechanicKey, VehicleMechanicKeys
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.mechanics.common import IMechanicComponent

@ReprInjector.withParent()
class ImprovedRammingController(VehicleDynamicComponent, IMechanicComponent):

    def __init__(self):
        super(ImprovedRammingController, self).__init__()
        self._initComponent()
        return

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.IMPROVED_RAMMING
