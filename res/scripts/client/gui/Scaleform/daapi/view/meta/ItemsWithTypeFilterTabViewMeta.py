# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ItemsWithTypeFilterTabViewMeta.py
from gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view import InventoryCategoryView

class ItemsWithTypeFilterTabViewMeta(InventoryCategoryView):

    def sellItem(self, itemId):
        self._printOverrideError('sellItem')
        return

    def resetFilter(self):
        self._printOverrideError('resetFilter')
        return

    def onFiltersChange(self, filters):
        self._printOverrideError('onFiltersChange')
        return

    def navigateToStore(self):
        self._printOverrideError('navigateToStore')
        return

    def upgradeItem(self, itemId):
        self._printOverrideError('upgradeItem')
        return

    def as_initTypeFilterS(self, typeFiltersVO):
        if self._isDAAPIInited():
            return self.flashObject.as_initTypeFilter(typeFiltersVO)
        return

    def as_resetFilterS(self, resetData):
        if self._isDAAPIInited():
            return self.flashObject.as_resetFilter(resetData)
        return

    def as_updateCounterS(self, shouldShow, displayString, isZeroCount):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCounter(shouldShow, displayString, isZeroCount)
        return
