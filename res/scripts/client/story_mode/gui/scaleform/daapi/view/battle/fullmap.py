# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/fullmap.py
from __future__ import absolute_import
import BattleReplay
from gui.Scaleform.daapi.view.battle.pve_base.fullmap import PveFullMapComponent
from story_mode.gui.scaleform.daapi.view.battle.minimap import BunkersPlugin, adjustBoundingBox, StoryModeMinimapPingPlugin, StoryModeArenaVehiclesPlugin

class StoryModeFullMapComponent(PveFullMapComponent):

    def _setupPlugins(self, arenaVisitor):
        setup = super(StoryModeFullMapComponent, self)._setupPlugins(arenaVisitor)
        setup['bunkers'] = BunkersPlugin
        setup['vehicles'] = StoryModeArenaVehiclesPlugin
        if not BattleReplay.g_replayCtrl.isPlaying:
            setup['pinging'] = StoryModeMinimapPingPlugin
        return setup

    def getBoundingBox(self):
        arenaVisitor = self.sessionProvider.arenaVisitor
        return adjustBoundingBox(*arenaVisitor.type.getBoundingBox())
