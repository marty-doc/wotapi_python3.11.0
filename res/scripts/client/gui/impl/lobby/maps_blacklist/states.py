# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/maps_blacklist/states.py
import typing
from gui.Scaleform.framework import ScopeTemplates
from gui.Scaleform.framework.entities.View import ViewKey
from gui.impl import backport
from gui.impl.lobby.maps_blacklist.maps_blacklist_view import MapsBlacklistView
from gui.lobby_state_machine.states import GuiImplViewLobbyState, SubScopeTopLayerState, LobbyStateDescription
from gui.impl.gen import R
if typing.TYPE_CHECKING:
    from gui.lobby_state_machine.lobby_state_machine import LobbyStateMachine

def registerStates(machine):
    machine.addState(MapsBlacklistState())
    return


def registerTransitions(machine):
    state = machine.getStateByCls(MapsBlacklistState)
    machine.addNavigationTransitionFromParent(state)
    return


@SubScopeTopLayerState.parentOf
class MapsBlacklistState(GuiImplViewLobbyState):
    STATE_ID = 'mapsBlacklist'
    VIEW_KEY = ViewKey(R.views.lobby.excluded_maps.ExcludedMapsView())

    def __init__(self):
        super(MapsBlacklistState, self).__init__(MapsBlacklistView, scope=ScopeTemplates.LOBBY_SUB_SCOPE)
        return

    def getNavigationDescription(self):
        return LobbyStateDescription(title=backport.text(R.strings.pages.titles.maps_blacklist()))
