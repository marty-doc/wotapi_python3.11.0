# Embedded file name: scripts/client/gui/impl/lobby/clan_supply/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.clan_supply.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()