# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ResearchViewMeta.py
from gui.Scaleform.framework.entities.View import View

class ResearchViewMeta(View):

    def request4Buy(self, itemCD):
        self._printOverrideError('request4Buy')
        return

    def request4Info(self, itemCD, rootCD):
        self._printOverrideError('request4Info')
        return

    def request4Restore(self, itemCD):
        self._printOverrideError('request4Restore')
        return

    def showSystemMessage(self, typeString, message):
        self._printOverrideError('showSystemMessage')
        return

    def goToBlueprintView(self, itemCD):
        self._printOverrideError('goToBlueprintView')
        return

    def goToNationChangeView(self, itemCD):
        self._printOverrideError('goToNationChangeView')
        return

    def goToVehicleCollection(self, nation):
        self._printOverrideError('goToVehicleCollection')
        return

    def as_setNodesStatesS(self, primary, data, isRequiredInvalidation=False):
        if self._isDAAPIInited():
            return self.flashObject.as_setNodesStates(primary, data, isRequiredInvalidation)
        return

    def as_setNext2UnlockS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setNext2Unlock(data)
        return

    def as_setVehicleTypeXPS(self, xps):
        if self._isDAAPIInited():
            return self.flashObject.as_setVehicleTypeXP(xps)
        return

    def as_setInventoryItemsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInventoryItems(data)
        return

    def as_setNodeVehCompareDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setNodeVehCompareData(data)
        return
