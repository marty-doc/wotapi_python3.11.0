# Embedded file name: scripts/client/gui/impl/lobby/dog_tags/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.dog_tags.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getContextMenuHandlers():
    return ()


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()