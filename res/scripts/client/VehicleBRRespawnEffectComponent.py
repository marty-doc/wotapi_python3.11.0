# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/VehicleBRRespawnEffectComponent.py
from __future__ import absolute_import
import CGF, Event
from helpers import dependency
from script_component.DynamicScriptComponent import DynamicScriptComponent
from skeletons.dynamic_objects_cache import IBattleDynamicObjectsCache
from skeletons.gui.battle_session import IBattleSessionProvider

class VehicleBRRespawnEffectComponent(DynamicScriptComponent):
    __dynObjectsCache = dependency.descriptor(IBattleDynamicObjectsCache)
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    onRespawned = Event.Event()

    def _onAvatarReady(self):
        self.__playEffect()
        self.onRespawned(self.entity.id)
        return

    def __playEffect(self):
        prefabPath = self.__dynObjectsCache.getConfig(self.__sessionProvider.arenaVisitor.getArenaGuiType()).getVehicleRespawnEffect()
        if not prefabPath:
            return
        vehGO = self.entity.entityGameObject
        transformComponent = vehGO.findRead(CGF.TransformComponent)
        CGF.loadAndCreatePrefab(prefabPath, vehGO.spaceID, transformComponent.worldPosition)
        return
