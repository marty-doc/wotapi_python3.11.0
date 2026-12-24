# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py
from gui.Scaleform.framework.entities.View import View

class MissionsPageMeta(View):

    def resetFilters(self):
        self._printOverrideError('resetFilters')
        return

    def onTabSelected(self, alias, prefix):
        self._printOverrideError('onTabSelected')
        return

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def as_setTabsDataProviderS(self, dataProvider):
        if self._isDAAPIInited():
            return self.flashObject.as_setTabsDataProvider(dataProvider)
        return

    def as_showFilterS(self, visible, topShadowVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_showFilter(visible, topShadowVisible)
        return

    def as_showFilterCounterS(self, countText, isFilterApplied):
        if self._isDAAPIInited():
            return self.flashObject.as_showFilterCounter(countText, isFilterApplied)
        return

    def as_blinkFilterCounterS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_blinkFilterCounter()
        return

    def as_setTabsCounterDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setTabsCounterData(data)
        return

    def as_showBattleMattersAnimationS(self, animPath, data):
        if self._isDAAPIInited():
            return self.flashObject.as_showBattleMattersAnimation(animPath, data)
        return
