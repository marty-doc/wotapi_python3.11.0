# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/battle/hint_panel/component.py
from __future__ import absolute_import
from fun_random.gui.Scaleform.daapi.view.battle.hint_panel import plugins
from gui.Scaleform.daapi.view.battle.shared.hint_panel.component import BattleHintPanel

class FunRandomBattleHintPanel(BattleHintPanel):

    def _createPlugins(self):
        commonPlugins = super(FunRandomBattleHintPanel, self)._createPlugins()
        return plugins.updatePlugins(commonPlugins)
