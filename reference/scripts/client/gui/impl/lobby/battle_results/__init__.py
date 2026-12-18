# Embedded file name: scripts/client/gui/impl/lobby/battle_results/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.battle_results.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()