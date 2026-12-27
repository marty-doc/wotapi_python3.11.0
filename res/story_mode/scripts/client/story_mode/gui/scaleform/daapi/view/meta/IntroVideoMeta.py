# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/meta/IntroVideoMeta.py
from gui.Scaleform.framework.entities.View import View

class IntroVideoMeta(View):

    def onVideoStarted(self):
        self._printOverrideError('onVideoStarted')
        return

    def onVideoComplete(self):
        self._printOverrideError('onVideoComplete')
        return

    def onSkipButtonVisible(self):
        self._printOverrideError('onSkipButtonVisible')
        return

    def onSkipButtonClicked(self):
        self._printOverrideError('onSkipButtonClicked')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setCurrentSubtitleS(self, text):
        if self._isDAAPIInited():
            return self.flashObject.as_setCurrentSubtitle(text)
        return

    def as_loadedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_loaded()
        return

    def as_pausePlaybackS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_pausePlayback()
        return

    def as_resumePlaybackS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_resumePlayback()
        return

    def as_handleKeydownS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_handleKeydown()
        return
