# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/prb_control/entities/epic/squad/components.py
from __future__ import absolute_import
import typing, account_helpers
from gui.prb_control.entities.base.squad.components import SquadRestrictionsProvider
from items.vehicles import getVehicleType
if typing.TYPE_CHECKING:
    from typing import List
    from items.vehicles import VehicleType

class EpicSquadRestrictionsProvider(SquadRestrictionsProvider):

    def _getAllSelectedVehicles(self, ignoreOwnVehiclesInUnit):
        unitMgrId, unit = self._unitEntity.getUnit(safe=True)
        if unit is None:
            return []
        else:
            ownDbID = account_helpers.getAccountDatabaseID()
            vehicles = []
            for slot in self._unitEntity.getSlotsIterator(unitMgrId, unit):
                if slot.player is not None and slot.player.isReady and slot.vehicle is not None:
                    if ignoreOwnVehiclesInUnit and slot.player.dbID == ownDbID:
                        continue
                    vehicles.append(getVehicleType(slot.vehicle.vehTypeCompDescr))

            return vehicles
