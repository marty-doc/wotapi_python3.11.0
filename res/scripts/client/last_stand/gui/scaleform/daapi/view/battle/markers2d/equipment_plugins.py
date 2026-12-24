# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/equipment_plugins.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.markers2d.plugins import EquipmentsMarkerPlugin
from gui.Scaleform.daapi.view.battle.shared.markers2d import settings

class LSEquipmentsMarkerPlugin(EquipmentsMarkerPlugin):
    LS_EQUIPMENT_MARKER_LINKAGE = 'LSFortConsumablesMarkerUI'
    LS_MARKERS = ('LSEventDeathZoneUI', )

    def _getMarkerLinkage(self, item):
        if item.getMarker() in self.LS_MARKERS:
            return self.LS_EQUIPMENT_MARKER_LINKAGE
        return settings.MARKER_SYMBOL_NAME.EQUIPMENT_MARKER
