# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StorageDevicesTabViewMeta.py
from gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle import FiltrableInventoryCategoryByVehicleTabView

class StorageDevicesTabViewMeta(FiltrableInventoryCategoryByVehicleTabView):

    def as_initModulesFilterS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_initModulesFilter(data)
        return

    def as_setBalanceValueS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setBalanceValue(value)
        return
