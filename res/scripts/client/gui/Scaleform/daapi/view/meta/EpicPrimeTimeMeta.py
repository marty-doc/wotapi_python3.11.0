# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py
from gui.Scaleform.daapi.view.lobby.prime_time_view_base import PrimeTimeViewBase

class EpicPrimeTimeMeta(PrimeTimeViewBase):

    def as_setHeaderTextS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setHeaderText(value)
        return

    def as_setBackgroundSourceS(self, source):
        if self._isDAAPIInited():
            return self.flashObject.as_setBackgroundSource(source)
        return

    def as_setFullscreenModeSupportedS(self, isSupported):
        if self._isDAAPIInited():
            return self.flashObject.as_setFullscreenModeSupported(isSupported)
        return

    def as_setCloseBtnVisibilityS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_setCloseBtnVisibility(isVisible)
        return

    def as_setShadowVisibilityS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_setShadowVisibility(isVisible)
        return
