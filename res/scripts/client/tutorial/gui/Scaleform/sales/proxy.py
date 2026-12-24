# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/tutorial/gui/Scaleform/sales/proxy.py
from __future__ import absolute_import
from tutorial.gui import GUI_EFFECT_NAME
from tutorial.gui.Scaleform import effects_player
from tutorial.gui.Scaleform.lobby.proxy import SfLobbyProxy

class SfSalesProxy(SfLobbyProxy):

    def __init__(self):
        effects = {(GUI_EFFECT_NAME.SHOW_HINT): (effects_player.ShowChainHint()), 
           (GUI_EFFECT_NAME.SET_CRITERIA): (effects_player.SetCriteriaEffect()), 
           (GUI_EFFECT_NAME.SET_TRIGGER): (effects_player.SetTriggerEffect())}
        super(SfSalesProxy, self).__init__(effects_player.EffectsPlayer(effects))
        return

    def getViewSettings(self):
        return {}

    def getViewsAliases(self):
        return {}
