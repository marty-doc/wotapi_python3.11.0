# Embedded file name: last_stand/scripts/client/last_stand/gui/battle_control/arena_info/arena_vos.py
from __future__ import absolute_import
from enum import Enum

class LSKeys(Enum):
    VOIP_CONNECTED = 'voipConnected'

    @staticmethod
    def getKeys(static = True):
        if static:
            return [(LSKeys.VOIP_CONNECTED, False)]
        return []

    @staticmethod
    def getSortingKeys(static = True):
        return []