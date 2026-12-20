# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/__init__.py
from __future__ import absolute_import

def getStateMachineRegistrators():
    from gui.Scaleform.daapi.view.lobby.store.browser.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()