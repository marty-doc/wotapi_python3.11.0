# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/battle_control/arena_info/arena_vos.py
from __future__ import absolute_import
from enum import Enum

class LSKeys(Enum):
    VOIP_CONNECTED = 'voipConnected'

    @staticmethod
    def getKeys(static=True):
        if static:
            return [(LSKeys.VOIP_CONNECTED, False)]
        return []

    @staticmethod
    def getSortingKeys(static=True):
        return []
