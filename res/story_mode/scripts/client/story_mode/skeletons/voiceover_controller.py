# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/skeletons/voiceover_controller.py
from __future__ import absolute_import
import typing
from skeletons.gui.game_control import IGameController
if typing.TYPE_CHECKING:
    from Event import Event

class IVoiceoverManager(IGameController):
    if typing.TYPE_CHECKING:
        onSubtitleShow = None
        onSubtitleHide = None
        onStarted = None
        onStopped = None

    @property
    def currentSubtitle(self):
        raise NotImplementedError
        return

    @property
    def currentCtx(self):
        raise NotImplementedError
        return

    @property
    def isPlaying(self):
        raise NotImplementedError
        return

    def stopVoiceover(self):
        raise NotImplementedError
        return

    def playVoiceover(self, voiceoverId, ctx=None, delay=None):
        raise NotImplementedError
        return
