# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/states.py
from __future__ import absolute_import
from gui.lobby_state_machine.states import SFViewLobbyState, SubScopeSubLayerState
from gui.Scaleform.framework.entities.View import ViewKey
from gui.Scaleform.genConsts.FUNRANDOM_ALIASES import FUNRANDOM_ALIASES

def registerStates(machine):
    machine.addState(FunRandomPrimeTimeState())
    return


def registerTransitions(machine):
    funRandomPrimeTime = machine.getStateByCls(FunRandomPrimeTimeState)
    machine.addNavigationTransitionFromParent(funRandomPrimeTime)
    return


@SubScopeSubLayerState.parentOf
class FunRandomPrimeTimeState(SFViewLobbyState):
    STATE_ID = 'funRandomPrimeTime'
    VIEW_KEY = ViewKey(FUNRANDOM_ALIASES.FUN_RANDOM_PRIME_TIME)
