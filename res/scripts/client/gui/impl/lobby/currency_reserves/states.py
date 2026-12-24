# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/currency_reserves/states.py
import typing
from gui.Scaleform.framework import ScopeTemplates
from gui.Scaleform.framework.entities.View import ViewKey
from gui.impl import backport
from gui.lobby_state_machine.states import GuiImplViewLobbyState, SubScopeTopLayerState, LobbyStateDescription
from gui.impl.gen import R
from gui.impl.lobby.currency_reserves.currency_reserves_view import CurrencyReservesView

def registerStates(machine):
    machine.addState(CurrencyReservesState())
    return


def registerTransitions(machine):
    currencyReserves = machine.getStateByCls(CurrencyReservesState)
    machine.addNavigationTransitionFromParent(currencyReserves)
    return


@SubScopeTopLayerState.parentOf
class CurrencyReservesState(GuiImplViewLobbyState):
    STATE_ID = 'currencyReserves'
    VIEW_KEY = ViewKey(R.views.mono.reserves.currency_reserves())

    def __init__(self):
        super(CurrencyReservesState, self).__init__(CurrencyReservesView, scope=ScopeTemplates.LOBBY_SUB_SCOPE)
        return

    def getNavigationDescription(self):
        return LobbyStateDescription(title=backport.text(R.strings.pages.titles.currency_reserves()))
