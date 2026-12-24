# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/wot_plus/states.py
from __future__ import absolute_import
import typing
from gui.impl import backport
from gui.impl.gen import R
from gui.lobby_state_machine.states import SFViewLobbyState, TopScopeTopLayerState, LobbyStateDescription
from gui.Scaleform.framework.entities.View import ViewKey
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS

def registerStates(machine):
    machine.addState(WotPlusInfoState())
    return


def registerTransitions(_):
    return


@TopScopeTopLayerState.parentOf
class WotPlusInfoState(SFViewLobbyState):
    STATE_ID = 'wotPlusInfo'
    VIEW_KEY = ViewKey(VIEW_ALIAS.WOT_PLUS_INFO_VIEW)

    def registerTransitions(self):
        lsm = self.getMachine()
        lsm.addNavigationTransitionFromParent(self)
        return

    def getNavigationDescription(self):
        return LobbyStateDescription(backport.text(R.strings.pages.titles.browser.wotplus_info()))
