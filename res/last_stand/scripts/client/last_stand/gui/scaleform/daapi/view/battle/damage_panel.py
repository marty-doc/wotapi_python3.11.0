# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_panel.py
from __future__ import absolute_import
from gui.battle_control.arena_info.settings import INVALIDATE_OP
from gui.Scaleform.daapi.view.battle.shared.damage_panel import DamagePanel

class LSDamagePanel(DamagePanel):

    def updateVehiclesInfo(self, updated, arenaDP):
        updated = [item for item in updated if item[0] & INVALIDATE_OP.VEHICLE_INFO]
        if updated:
            super(LSDamagePanel, self).updateVehiclesInfo(updated, arenaDP)
        return
