# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryForSellViewMeta.py
from gui.Scaleform.daapi.view.lobby.storage.category_view import InventoryCategoryView

class StorageCategoryForSellViewMeta(InventoryCategoryView):

    def navigateToStore(self):
        self._printOverrideError('navigateToStore')
        return

    def selectItem(self, itemId, isSelected):
        self._printOverrideError('selectItem')
        return

    def selectAll(self, isSelected):
        self._printOverrideError('selectAll')
        return

    def sellItem(self, itemId):
        self._printOverrideError('sellItem')
        return

    def sellAll(self):
        self._printOverrideError('sellAll')
        return

    def as_initS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_init(data)
        return
