# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/shared/tooltips/comp7_light_tooltips.py
from __future__ import absolute_import
from comp7_core.gui.shared.tooltips.comp7_core_tooltips import RoleSkillLobbyTooltipData, RoleSkillBattleTooltipData
from helpers import dependency
from skeletons.gui.game_control import IComp7LightController

class Comp7LightRoleSkillLobbyTooltipData(RoleSkillLobbyTooltipData):
    __comp7LightController = dependency.descriptor(IComp7LightController)

    @property
    def _modeController(self):
        return self.__comp7LightController


class Comp7LightRoleSkillBattleTooltipData(RoleSkillBattleTooltipData):
    __comp7LightController = dependency.descriptor(IComp7LightController)

    @property
    def _modeController(self):
        return self.__comp7LightController
