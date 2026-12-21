# Embedded file name: scripts/client/gui/impl/lobby/maps_blacklist/__init__.py


def getStateMachineRegistrators():
    from gui.impl.lobby.maps_blacklist.states import registerStates, registerTransitions
    return (registerStates, registerTransitions)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()