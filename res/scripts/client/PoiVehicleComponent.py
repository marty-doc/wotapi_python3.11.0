# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/PoiVehicleComponent.py
from __future__ import absolute_import
import CGF
from PoiBaseComponent import PoiBaseComponent
from points_of_interest.components import PoiVehicleStateComponent

class PoiVehicleComponent(PoiBaseComponent):

    def __init__(self):
        super(PoiVehicleComponent, self).__init__()
        self.__isDead = False
        return

    def onDestroy(self):
        if self._poiGameObject:
            self._poiGameObject.removeComponent(PoiVehicleStateComponent)
        self.__isDead = True
        super(PoiVehicleComponent, self).onDestroy()
        return

    def _onAvatarReady(self):
        if not self.__isDead:
            queue = CGF.CommandQueue(self.spaceID)
            queue.removeComponent(self._poiGameObject, PoiVehicleStateComponent)
            queue.createComponent(self._poiGameObject, PoiVehicleStateComponent, self.pointID)
        return
