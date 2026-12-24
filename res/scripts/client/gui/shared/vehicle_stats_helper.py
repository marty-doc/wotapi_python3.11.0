# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/vehicle_stats_helper.py
from __future__ import absolute_import
import typing
from helpers import dependency
from skeletons.gui.shared import IItemsCache
if typing.TYPE_CHECKING:
    import Vehicle
DEFAULT_VEHICLE_STATS = 0

@dependency.replace_none_kwargs(itemsCache=IItemsCache)
def getStatTrackersVehicleStats(vehCD, vehicle=None, databaseID=None, itemsCache=None):
    if vehicle:
        from PlatoonTank import PlatoonTank
        if isinstance(vehicle, PlatoonTank):
            return vehicle.getStFrags()
    accDossier = itemsCache.items.getAccountDossier(databaseID=databaseID)
    vehStats = accDossier.getStatTrackersVehicleStatsBlock().getVehicles().get(vehCD)
    if vehStats:
        return vehStats.frags
    return DEFAULT_VEHICLE_STATS
