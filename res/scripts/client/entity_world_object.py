# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/entity_world_object.py
from __future__ import absolute_import
import BigWorld

class EntityWorldObject(BigWorld.Entity):

    def __init__(self):
        self.worldObject = None
        return

    def onEnterWorld(self, *args):
        self.worldObject = self._loadWorldObject()
        return

    def onLeaveWorld(self):
        if self.worldObject is not None:
            self.worldObject.deactivate()
            self.worldObject.destroy()
            self.worldObject.stopLoading = True
            self.worldObject = None
        return

    def _loadWorldObject(self):
        raise NotImplementedError
        return

    def _registerWorldObject(self, worldObject):
        self.worldObject = worldObject
        self.worldObject.setMotor(self.matrix)
        self.worldObject.activate()
        return
