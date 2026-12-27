# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py
from __future__ import absolute_import
from constants import ARENA_GUI_TYPE
from frontline.constants.common import FRONTLINE_GROUPS
from gui.impl.battle.battle_page.ammunition_panel.groups_controller import RespawnAmmunitionGroupsController
from gui.impl.common.ammunition_panel.ammunition_groups_controller import RANDOM_GROUPS
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider

class FLRespawnAmmunitionGroupsController(RespawnAmmunitionGroupsController):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def _getGroups(self):
        arenaGuiType = self.__sessionProvider.arenaVisitor.getArenaGuiType()
        if arenaGuiType in (ARENA_GUI_TYPE.EPIC_BATTLE, ARENA_GUI_TYPE.EPIC_TRAINING):
            return FRONTLINE_GROUPS
        return RANDOM_GROUPS
