# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.storage.category_view import InventoryCategoryView
from gui.shared.gui_items import GUI_ITEM_TYPE

class VehicleView(InventoryCategoryView):

    def _populate(self):
        super(VehicleView, self)._populate()
        self._itemsCache.onSyncCompleted += self._onCacheResync
        return

    def _dispose(self):
        self._itemsCache.onSyncCompleted -= self._onCacheResync
        super(VehicleView, self)._dispose()
        return

    def _buildItems(self):
        return

    def _getVO(self, item):
        return

    def _getItemTypeID(self):
        return GUI_ITEM_TYPE.VEHICLE

    def _onCacheResync(self, *args):
        raise NotImplementedError
        return
