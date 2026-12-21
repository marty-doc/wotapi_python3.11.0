# Embedded file name: scripts/client/gui/impl/lobby/crystals_promo/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.crystals_promo.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()