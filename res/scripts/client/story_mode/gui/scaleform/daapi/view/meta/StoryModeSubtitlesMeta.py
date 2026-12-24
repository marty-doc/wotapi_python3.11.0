# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/meta/StoryModeSubtitlesMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class StoryModeSubtitlesMeta(BaseDAAPIComponent):

    def as_setNonOnboardingS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_setNonOnboarding()
        return

    def as_showS(self, message):
        if self._isDAAPIInited():
            return self.flashObject.as_show(message)
        return

    def as_hideS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hide()
        return
