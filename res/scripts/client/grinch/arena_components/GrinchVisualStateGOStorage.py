# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/arena_components/GrinchVisualStateGOStorage.py
from __future__ import absolute_import
from arena_component_system.client_arena_component_system import ClientArenaComponent

class GrinchVisualStateGOStorage(ClientArenaComponent):

    def __init__(self, componentSystem):
        super(GrinchVisualStateGOStorage, self).__init__(componentSystem)
        self.__storedGOs = {}
        return

    def destroy(self):
        for vehicleDict in self.__storedGOs.values():
            vehicleDict.clear()

        self.__storedGOs.clear()
        super(GrinchVisualStateGOStorage, self).destroy()
        return

    def storeGO(self, vehicleGameObjectId, componentName, go):
        if vehicleGameObjectId not in self.__storedGOs:
            self.__storedGOs[vehicleGameObjectId] = {}
        self.__storedGOs[vehicleGameObjectId][componentName] = go
        return

    def retrieveGO(self, vehicleGameObjectId, componentName):
        vehicleComponents = self.__storedGOs.get(vehicleGameObjectId, None)
        if vehicleComponents:
            return vehicleComponents.pop(componentName, None)
        else:
            return
