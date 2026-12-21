# Embedded file name: frontline/scripts/client/frontline/gui/impl/lobby/__init__.py
from __future__ import absolute_import

def getStateMachineRegistrators():
    from frontline.gui.impl.lobby.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()