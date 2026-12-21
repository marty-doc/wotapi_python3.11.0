# Embedded file name: comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/__init__.py
from __future__ import absolute_import

def getStateMachineRegistrators():
    from comp7_light.gui.impl.lobby.hangar.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()