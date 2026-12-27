# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py
from __future__ import absolute_import
import Event

class SpawnKeyPointTeamInfoBase(object):

    def __init__(self):
        super(SpawnKeyPointTeamInfoBase, self).__init__()
        self.__placed = self.isVehiclePlaced()
        self.__em = em = Event.EventManager()
        self.onReceiveAvailableSpawnKeyPoints = Event.Event(em)
        self.onReceiveTeamSpawnKeyPoints = Event.Event(em)
        self.onReceiveSpawnKeyPointsCloseTime = Event.Event(em)
        self.onCloseChooseSpawnKeyPointsWindow = Event.Event(em)
        return

    def _avatar(self):
        return

    def onDestroy(self):
        self.__em.clear()
        return

    def _doLog(self, msg):
        return

    def set_availableSpawnKeyPoints(self, prev):
        self.onReceiveAvailableSpawnKeyPoints(self.availableSpawnKeyPoints)
        return

    def set_teamSpawnKeyPoints(self, prev):
        if self.__placed:
            return
        self.__placed = self.isVehiclePlaced()
        if self.__placed:
            self.onCloseChooseSpawnKeyPointsWindow()
            return
        self.onReceiveTeamSpawnKeyPoints(self.teamSpawnKeyPoints)
        return

    def set_spawnKeyPointsCloseTime(self, prev):
        self.onReceiveSpawnKeyPointsCloseTime(self.spawnKeyPointsCloseTime)
        return

    @property
    def placed(self):
        return self.__placed

    def isVehiclePlaced(self):
        vehicleID = self._avatar().playerVehicleID
        for keyPoint in self.teamSpawnKeyPoints:
            if keyPoint.vehID == vehicleID:
                return keyPoint.placed

        return False
