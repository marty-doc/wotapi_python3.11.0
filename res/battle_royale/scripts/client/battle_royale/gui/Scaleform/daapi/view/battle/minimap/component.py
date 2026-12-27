# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/battle/minimap/component.py
from __future__ import absolute_import
import logging
from battle_royale.gui.Scaleform.daapi.view.battle.minimap import plugins
from gui.Scaleform.daapi.view.battle.epic.minimap import EpicMinimapComponent
_logger = logging.getLogger(__name__)

class BattleRoyaleMinimapComponent(EpicMinimapComponent):

    def _setupPlugins(self, arenaVisitor):
        setup = super(BattleRoyaleMinimapComponent, self)._setupPlugins(arenaVisitor)
        setup[plugins.PERSONAL_PLUGIN] = plugins.BattleRoyalePersonalEntriesPlugin
        setup[plugins.DEATH_ZONES_PLUGIN] = plugins.DeathZonesPlugin
        setup[plugins.RADAR_PLUGIN] = plugins.RadarPlugin
        setup[plugins.DETECTOR_PLUGIN] = plugins.DetectorPlugin
        setup[plugins.AIRDROP_PLUGIN] = plugins.AirDropPlugin
        setup[plugins.VEHICLES_PLUGIN] = plugins.BattleRoyaleVehiclePlugin
        setup[plugins.PINGING_PLUGIN] = plugins.BattleRoyalMinimapPingPlugin
        return setup
