# Embedded file name: scripts/client/gui/impl/lobby/daily_experience/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.daily_experience.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getContextMenuHandlers():
    return ()


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()