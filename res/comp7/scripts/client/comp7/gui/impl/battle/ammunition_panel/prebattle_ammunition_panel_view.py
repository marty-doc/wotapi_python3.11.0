# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/battle/ammunition_panel/prebattle_ammunition_panel_view.py
from __future__ import absolute_import
from comp7_core.gui.impl.battle.ammunition_panel.prebattle_ammunition_panel_view import Comp7CorePrebattleAmmunitionPanelView
from helpers import dependency
from skeletons.gui.game_control import IComp7Controller

class Comp7PrebattleAmmunitionPanelView(Comp7CorePrebattleAmmunitionPanelView):
    __comp7Controller = dependency.descriptor(IComp7Controller)

    @property
    def _modeController(self):
        return self.__comp7Controller
