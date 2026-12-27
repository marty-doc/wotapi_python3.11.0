# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/stronghold/manager.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.markers2d import MarkersManager
from gui.Scaleform.daapi.view.battle.stronghold.plugins import StrongholdVehicleMarkerPlugin

class StrongholdMarkersManager(MarkersManager):

    def _setupPlugins(self, arenaVisitor):
        setup = super(StrongholdMarkersManager, self)._setupPlugins(arenaVisitor)
        setup['vehicles'] = StrongholdVehicleMarkerPlugin
        return setup
