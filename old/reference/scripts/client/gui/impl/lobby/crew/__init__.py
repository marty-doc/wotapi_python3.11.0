# Embedded file name: scripts/client/gui/impl/lobby/crew/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.crew.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()