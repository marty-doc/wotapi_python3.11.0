# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/NetworkVehicleHierarchy.py
from __future__ import absolute_import
from vehicle_hierarchy import createClientVehicleHierarchy, removeClientVehicleHierarchy
from vehicles.components.vehicle_component import VehicleDynamicComponent

class NetworkVehicleHierarchy(VehicleDynamicComponent):

    def __init__(self):
        super(NetworkVehicleHierarchy, self).__init__()
        self._initComponent()
        return

    def onDestroy(self):
        gameObject = self.entity.entityGameObject
        if gameObject is not None:
            removeClientVehicleHierarchy(gameObject)
        super(NetworkVehicleHierarchy, self).onDestroy()
        return

    def _onAppearanceReady(self):
        super(NetworkVehicleHierarchy, self)._onAppearanceReady()
        self.__create()
        return

    def __create(self):
        gameObject = self.entity.entityGameObject
        if gameObject is None:
            return
        else:
            createClientVehicleHierarchy(gameObject, self.hierarchyInfo, True)
            return
