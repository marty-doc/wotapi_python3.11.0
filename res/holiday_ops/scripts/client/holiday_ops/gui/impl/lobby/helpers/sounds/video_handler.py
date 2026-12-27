# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/video_handler.py
from __future__ import absolute_import
import WWISE, Windowing

class VideoStartStopHandler(object):
    _videoStates = None
    _videoSoundEvents = None
    __slots__ = ('__started', '__checkPauseOnStart')

    def __init__(self, checkPauseOnStart=True):
        self.__checkPauseOnStart = checkPauseOnStart
        self.__started = False
        return

    def setIsNeedPause(self, isNeedPause):
        if not self.__started:
            return
        if isNeedPause:
            WWISE.WW_eventGlobal(self._videoSoundEvents.VIDEO_PAUSE)
            WWISE.WW_setState(self._videoStates.GROUP, self._videoStates.DONE)
        else:
            WWISE.WW_eventGlobal(self._videoSoundEvents.VIDEO_RESUME)
            WWISE.WW_setState(self._videoStates.GROUP, self._videoStates.START)
        return

    def onVideoStartEvent(self, eventName):
        WWISE.WW_eventGlobal(eventName)
        WWISE.WW_setState(self._videoStates.GROUP, self._videoStates.START)
        self.__started = True
        if self.__checkPauseOnStart and not Windowing.isWindowAccessible():
            WWISE.WW_eventGlobal(self._videoSoundEvents.VIDEO_PAUSE)
        return

    def onVideoDone(self):
        if self.__started:
            WWISE.WW_eventGlobal(self._videoSoundEvents.VIDEO_DONE)
            WWISE.WW_setState(self._videoStates.GROUP, self._videoStates.DONE)
            self.__started = False
        return
