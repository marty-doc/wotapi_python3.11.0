# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/cgf/grinch_stealth_system.py
from __future__ import absolute_import
import CGF
from Math import Vector3
from typing import TYPE_CHECKING
from grinch.cgf.components import ExpirableStealth
from grinch.cgf.utils import getVehicleFromGO, getDerivedUUID
if TYPE_CHECKING:
    from typing import Tuple
    from Vehicle import Vehicle
DEFAULT_PREFAB_POSITION = Vector3(0, 0, 0)
_STEALTH_PREFAB = 'content/CGFPrefabs/grinch/abilities/stealth.prefab'
STEALTH = 'stealth'

class GrinchStealthSystem(CGF.System):
    Removed = CGF.RemoveReaction(CGF.GameObject, CGF.ReactRo(ExpirableStealth))
    Activated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRo(ExpirableStealth))
    Reactions = CGF.Reactions(Removed, Activated)

    def update(self):
        for expirableGO, _ in self.reaction(self.Removed):
            self._onComponentRemoved(expirableGO)

        for expirableGO, _ in self.reaction(self.Activated):
            self._onComponentAdded(expirableGO)

        return

    def _onComponentAdded(self, expirableGO):
        vehicle = getVehicleFromGO(self.spaceID, expirableGO)
        if not vehicle.isPlayerTeam:
            return
        CGF.loadAndCreatePrefabWithParent(_STEALTH_PREFAB, vehicle.entityGameObject, DEFAULT_PREFAB_POSITION, uuid=getDerivedUUID(expirableGO.uuid, STEALTH))
        return

    def _onComponentRemoved(self, expirableGO):
        vehicle = getVehicleFromGO(self.spaceID, expirableGO)
        if vehicle and not vehicle.isPlayerTeam:
            return
        q = CGF.CommandQueue(self.gom)
        baseUUID = self.gom.gameObjectUuid(expirableGO)
        prefabUUID = getDerivedUUID(baseUUID, STEALTH)
        go = self.gom.gameObject(prefabUUID)
        if go and go.valid:
            q.removeGameObject(go)
            q.submit()
            return
        CGF.cancelCreateRequest(self.spaceID, prefabUUID)
        return
