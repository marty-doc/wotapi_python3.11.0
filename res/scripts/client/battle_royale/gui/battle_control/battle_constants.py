# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/battle_control/battle_constants.py
from __future__ import absolute_import
from gui.battle_control.battle_constants import TIMER_VIEW_STATE
from death_zones_helpers import ZONE_STATE

class BrTimerViewState(TIMER_VIEW_STATE):
    DAMAGING = 'damaging'

    @staticmethod
    def fromZone(state):
        if state == ZONE_STATE.CRITICAL:
            return BrTimerViewState.CRITICAL
        else:
            if state == ZONE_STATE.WARNING:
                return BrTimerViewState.WARNING
            return
