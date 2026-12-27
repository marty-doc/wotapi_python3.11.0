# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_triggers.py
from __future__ import absolute_import
from gui.battle_control.controllers.consumables.equipment_ctrl import _OrderItem, _ReplayOrderItem
from gui.Scaleform.genConsts.BATTLE_MARKERS_CONSTS import BATTLE_MARKERS_CONSTS

class _EventArtilleryItem(_OrderItem):

    def getMarker(self):
        return 'LSEventDeathZoneUI'

    def getMarkerColor(self):
        return BATTLE_MARKERS_CONSTS.COLOR_RED


class _ReplayEventArtilleryItem(_ReplayOrderItem):

    def getMarker(self):
        return 'LSEventDeathZoneUI'

    def getMarkerColor(self):
        return BATTLE_MARKERS_CONSTS.COLOR_RED
