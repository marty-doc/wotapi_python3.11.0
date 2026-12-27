# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_loading/state_machine/states/idle.py
from frameworks_common.state_machine import StateFlags
import game_loading_bindings
from gui.game_loading import loggers
from gui.game_loading.state_machine.states.base import BaseState
from gui.game_loading.state_machine.const import GameLoadingStates, LOADING_VIEW_FADE_OUT_DURATION
_logger = loggers.getStatesLogger()

class IdleState(BaseState):
    __slots__ = ()

    def __init__(self, flags=StateFlags.UNDEFINED):
        super(IdleState, self).__init__(stateID=GameLoadingStates.IDLE.value, flags=flags)
        return

    def _onEntered(self, event):
        super(IdleState, self)._onEntered(event)
        if game_loading_bindings.isViewOpened():
            _logger.debug('[%s] closing GF view.', self)
            game_loading_bindings.destroyLoadingView(LOADING_VIEW_FADE_OUT_DURATION)
        _logger.debug('[%s] entered.', self)
        return
