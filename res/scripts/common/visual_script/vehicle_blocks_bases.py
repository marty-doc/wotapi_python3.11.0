# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/visual_script/vehicle_blocks_bases.py
from __future__ import absolute_import
from visual_script.block import Block
from visual_script.slot_types import SLOT_TYPE, arrayOf
from visual_script.vehicle_blocks import VehicleMeta

class NoCrewCriticalBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(NoCrewCriticalBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.BOOL, self._execute)
        return

    def _execute(self):
        return


class NoDeviceCriticalBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(NoDeviceCriticalBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.BOOL, self._execute)
        return

    def _execute(self):
        return


class NoInnerDeviceDamagedBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(NoInnerDeviceDamagedBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.BOOL, self._execute)
        return

    def _execute(self):
        return


class OptionalDevicesBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(OptionalDevicesBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', arrayOf(SLOT_TYPE.STR), self._execute)
        return

    def _execute(self):
        return


class VehicleClassBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(VehicleClassBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('className', SLOT_TYPE.STR, self._execute)
        return

    def _execute(self):
        return


class GetTankOptDevicesHPModBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(GetTankOptDevicesHPModBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.FLOAT, self._execute)
        return

    def _execute(self):
        return


class GunTypeInfoBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(GunTypeInfoBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', arrayOf(SLOT_TYPE.STR), self._execute)
        return

    def _execute(self):
        return


class VehicleForwardSpeedBase(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(VehicleForwardSpeedBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('fwdSpeed', SLOT_TYPE.FLOAT, self._execute)
        return

    def _execute(self):
        return


class VehicleCooldownEquipmentBase(Block):

    def __init__(self, *args, **kwargs):
        super(VehicleCooldownEquipmentBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('cdEquipment', arrayOf(SLOT_TYPE.STR), self._execute)
        return

    def _execute(self):
        return


class VehicleClipFullAndReadyBase(Block):

    def __init__(self, *args, **kwargs):
        super(VehicleClipFullAndReadyBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.BOOL, self._execute)
        return

    def _execute(self):
        return


class IsInHangarBase(Block):

    def __init__(self, *args, **kwargs):
        super(IsInHangarBase, self).__init__(*args, **kwargs)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.BOOL, self._execute)
        return

    def _execute(self):
        return


class VehicleRadioDistanceBase(Block):

    def __init__(self, *args, **kwargs):
        super(VehicleRadioDistanceBase, self).__init__(*args, **kwargs)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._outSlot = self._makeDataOutputSlot('res', SLOT_TYPE.FLOAT, self._execute)
        return

    def _execute(self):
        return
