# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/avatar_components/VehiclesSpawnListStorage.py
from __future__ import absolute_import
import logging
from future.moves import pickle
from Event import Event
from VehiclesSpawnListStorageCommon import convertTuplesToVehicleSpawnData
_logger = logging.getLogger(__name__)

class VehiclesSpawnListStorage(object):

    def __init__(self):
        super(VehiclesSpawnListStorage, self).__init__()
        self.onSpawnListUpdated = Event()
        return

    def handleKey(self, isDown, key, mods):
        return

    def onBecomePlayer(self):
        return

    def onBecomeNonPlayer(self):
        return

    def updateSpawnList(self, spawnListData):
        spawnList = convertTuplesToVehicleSpawnData(pickle.loads(spawnListData))
        self.onSpawnListUpdated(spawnList)
        return
