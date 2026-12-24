# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_loading/state_machine/states/login_screen.py
import typing, game_loading_bindings
from frameworks_common.state_machine import StateFlags
from gui.game_loading.state_machine.const import GameLoadingStates
from gui.game_loading.state_machine.models import ImageViewSettingsModel
from gui.game_loading.state_machine.states.slide import StaticSlideState
if typing.TYPE_CHECKING:
    from gui.game_loading.resources.cdn.images import CdnImagesResources

class LoginScreenState(StaticSlideState):
    __slots__ = ('_nextSlideDuration', )

    def __init__(self, images, nextSlideDuration, viewSettings):
        super(LoginScreenState, self).__init__(stateID=GameLoadingStates.LOGIN_SCREEN.value, flags=StateFlags.UNDEFINED, images=images, imageViewSettings=viewSettings)
        self._nextSlideDuration = nextSlideDuration
        return

    @property
    def nextSlideDuration(self):
        return self._nextSlideDuration

    def _onEntered(self, event):
        super(LoginScreenState, self)._onEntered(event)
        game_loading_bindings.bringLoadingViewToBottom()
        return
