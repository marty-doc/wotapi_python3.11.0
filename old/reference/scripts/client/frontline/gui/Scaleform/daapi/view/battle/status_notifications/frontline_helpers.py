# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/frontline_helpers.py
from __future__ import absolute_import
from items import vehicles

def getEquipmentById(equipmentId):
    return vehicles.g_cache.equipments()[equipmentId]


def getSmokeDataByPredicate(smokeInfo, teamPredicate, postEffectPredicate):
    if smokeInfo is None or not teamPredicate or not postEffectPredicate:
        return (None, None)
    elif teamPredicate(smokeInfo['team']) and postEffectPredicate(smokeInfo['expiring']):
        return (smokeInfo['endTime'], getEquipmentById(smokeInfo['equipmentID']))
    else:
        return (None, None)