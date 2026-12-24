# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/BasicMine.py
from __future__ import absolute_import
from battleground.mines_object import loadMines
from entity_world_object import EntityWorldObject

class BasicMine(EntityWorldObject):

    def set_isDetonated(self, prev=None):
        if self.isDetonated:
            if self.worldObject is not None:
                self.worldObject.detonate()
        return

    def _loadWorldObject(self):
        return loadMines(self.ownerVehicleID, self._registerWorldObject)

    def _registerWorldObject(self, worldObject):
        worldObject.setPosition(self.position)
        worldObject.setIsEnemyMarkerEnabled(self.isMarkerEnabled)
        worldObject.setIsActivated(self.isActivated)
        worldObject.setActivationTimeDelay(self.activationTimeDelay)
        worldObject.setMineNumber(self.mineNumber)
        super(BasicMine, self)._registerWorldObject(worldObject)
        return

    def set_isActivated(self, prev=None):
        if self.isActivated:
            if self.worldObject is not None:
                self.worldObject.activateMine()
        return

    def set_isMarkerEnabled(self, prev=None):
        if self.worldObject is not None:
            self.worldObject.enableEnemyIdleEffect(self.isMarkerEnabled)
        return
