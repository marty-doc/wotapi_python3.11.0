# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryPersonalReservesViewMeta.py
from gui.Scaleform.daapi.view.lobby.storage.category_view import BaseCategoryView

class StorageCategoryPersonalReservesViewMeta(BaseCategoryView):

    def navigateToStore(self):
        self._printOverrideError('navigateToStore')
        return

    def activateReserve(self, boosterId):
        self._printOverrideError('activateReserve')
        return

    def resetFilter(self):
        self._printOverrideError('resetFilter')
        return

    def onFiltersChange(self, filters):
        self._printOverrideError('onFiltersChange')
        return

    def onInfoClicked(self):
        self._printOverrideError('onInfoClicked')
        return

    def as_initS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_init(data)
        return

    def as_initFilterS(self, typeFiltersVO):
        if self._isDAAPIInited():
            return self.flashObject.as_initFilter(typeFiltersVO)
        return

    def as_resetFilterS(self, resetData):
        if self._isDAAPIInited():
            return self.flashObject.as_resetFilter(resetData)
        return

    def as_updateCounterS(self, shouldShow, displayString, isZeroCount):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCounter(shouldShow, displayString, isZeroCount)
        return
