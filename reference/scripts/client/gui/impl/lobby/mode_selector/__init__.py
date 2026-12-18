# Embedded file name: scripts/client/gui/impl/lobby/mode_selector/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.mode_selector.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()