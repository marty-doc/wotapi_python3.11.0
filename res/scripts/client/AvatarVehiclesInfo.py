# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/AvatarVehiclesInfo.py
from __future__ import absolute_import
import BigWorld
from Vehicle import Vehicle
from AvatarVehiclesInfoBase import AvatarVehiclesInfoBase

class AvatarVehiclesInfo(AvatarVehiclesInfoBase):

    def setVehInfo_isAlive(self, vehInfo, diff):
        vehID = vehInfo['vehicleID']
        if BigWorld.entities.get(vehID) is None and diff.new and not diff.prev:
            Vehicle.respawnVehicle(vehID, vehInfo['compDescr'], vehInfo['outfitCD'])
        super(AvatarVehiclesInfo, self).setVehInfo_isAlive(vehInfo, diff)
        return
