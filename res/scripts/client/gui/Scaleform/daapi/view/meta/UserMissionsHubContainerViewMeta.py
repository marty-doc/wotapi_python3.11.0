# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/UserMissionsHubContainerViewMeta.py
from gui.Scaleform.framework.entities.View import View

class UserMissionsHubContainerViewMeta(View):

    def resetFilters(self):
        self._printOverrideError('resetFilters')
        return

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def as_showFilterCounterS(self, countText, isFilterApplied):
        if self._isDAAPIInited():
            return self.flashObject.as_showFilterCounter(countText, isFilterApplied)
        return

    def as_blinkFilterCounterS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_blinkFilterCounter()
        return

    def as_updateCommonMissionsTabVisibilityS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCommonMissionsTabVisibility(isVisible)
        return

    def as_updateCommonMissionsTabPositionS(self, posY, maxHeight):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCommonMissionsTabPosition(posY, maxHeight)
        return

    def as_setBackgroundS(self, source):
        if self._isDAAPIInited():
            return self.flashObject.as_setBackground(source)
        return
