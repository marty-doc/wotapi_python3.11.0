# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class VehicleSelectorPopupMeta(AbstractWindowView):

    def onFiltersUpdate(self, nation, vehicleType, isMain, level, compatibleOnly):
        self._printOverrideError('onFiltersUpdate')
        return

    def onSelectVehicles(self, items):
        self._printOverrideError('onSelectVehicles')
        return

    def as_setFiltersDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setFiltersData(data)
        return

    def as_setListDataS(self, listData, selectedItems):
        if self._isDAAPIInited():
            return self.flashObject.as_setListData(listData, selectedItems)
        return

    def as_setListRendererS(self, listRenderer):
        if self._isDAAPIInited():
            return self.flashObject.as_setListRenderer(listRenderer)
        return

    def as_setListModeS(self, isMultipleSelect):
        if self._isDAAPIInited():
            return self.flashObject.as_setListMode(isMultipleSelect)
        return

    def as_setTextsS(self, titleText, infoText, selectButtonLabel, cancelButtonLabel):
        if self._isDAAPIInited():
            return self.flashObject.as_setTexts(titleText, infoText, selectButtonLabel, cancelButtonLabel)
        return
