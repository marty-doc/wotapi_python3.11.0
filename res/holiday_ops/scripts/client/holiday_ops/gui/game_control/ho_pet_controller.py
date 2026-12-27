# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_pet_controller.py
from __future__ import absolute_import
from gui.pet_system.pet_animation_helper import StoragePrefabProxy
from gui.pet_system.pet_controller import PetSystemController
from helpers import dependency
from holiday_ops.skeletons.game_control import IFriendServiceController
from pet_system_common.pet_constants import StorageStaticTrigger

class HOPetController(PetSystemController):
    __friendService = dependency.descriptor(IFriendServiceController)

    def __init__(self):
        super(HOPetController, self).__init__()
        self._storageProxy = HOStoragePrefabProxy(self)
        return

    def _addListeners(self):
        self.__friendService.onFriendHangarEnter += self.__onFriendHangarUpdated
        self.__friendService.onFriendHangarExit += self.__onFriendHangarUpdated
        super(HOPetController, self)._addListeners()
        return

    def _removeListeners(self):
        self.__friendService.onFriendHangarEnter -= self.__onFriendHangarUpdated
        self.__friendService.onFriendHangarExit -= self.__onFriendHangarUpdated
        super(HOPetController, self)._removeListeners()
        return

    def __onFriendHangarUpdated(self, *_):
        self._storageProxy.setStorageStaticTrigger(StorageStaticTrigger.EMPTY)
        self.changePet(self.getPetIDInHangar())
        return

    def getPetIDInHangar(self, reset=False):
        if self.__friendService.isInFriendHangar:
            self._petInHangar = None
            return
        else:
            return super(HOPetController, self).getPetIDInHangar(reset)


class HOStoragePrefabProxy(StoragePrefabProxy):
    __friendService = dependency.descriptor(IFriendServiceController)

    @property
    def storageStaticTrigger(self):
        if self.__friendService.isInFriendHangar:
            return StorageStaticTrigger.EMPTY
        return super(HOStoragePrefabProxy, self).storageStaticTrigger
