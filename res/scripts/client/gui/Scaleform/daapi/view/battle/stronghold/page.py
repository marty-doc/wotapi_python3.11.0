# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/stronghold/page.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.classic import ClassicPage
from gui.Scaleform.daapi.view.battle.shared.crosshair import CrosshairPanelContainer
from gui.Scaleform.daapi.view.battle.shared.markers2d.manager import KillCamMarkersManager
from gui.Scaleform.daapi.view.battle.stronghold.manager import StrongholdMarkersManager
from gui.Scaleform.genConsts.BATTLE_VIEW_ALIASES import BATTLE_VIEW_ALIASES
_STRONGHOLD_EXTERNAL_COMPONENTS = (
 CrosshairPanelContainer, StrongholdMarkersManager, KillCamMarkersManager)

class StrongholdPage(ClassicPage):

    def __init__(self, components=None, external=_STRONGHOLD_EXTERNAL_COMPONENTS, fullStatsAlias=BATTLE_VIEW_ALIASES.FULL_STATS, **kwargs):
        super(StrongholdPage, self).__init__(components=components, external=external, fullStatsAlias=fullStatsAlias)
        self.__soundControl = None
        return
