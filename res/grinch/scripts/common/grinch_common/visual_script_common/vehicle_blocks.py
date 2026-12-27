# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/common/grinch_common/visual_script_common/vehicle_blocks.py
from __future__ import absolute_import
from visual_script.block import Block
from visual_script.slot_types import SLOT_TYPE
from visual_script.vehicle_blocks import VehicleMeta

class GetVehicleName(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(GetVehicleName, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._name = self._makeDataOutputSlot('name', SLOT_TYPE.STR, self._getName)
        return

    def _getName(self):
        vehicle = self._vehicle.getValue()
        name = vehicle.typeDescriptor.name
        self._name.setValue(name)
        return
