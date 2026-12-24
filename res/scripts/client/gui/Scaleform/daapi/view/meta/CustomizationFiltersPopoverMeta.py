# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/CustomizationFiltersPopoverMeta.py
from gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView import SmartPopOverView

class CustomizationFiltersPopoverMeta(SmartPopOverView):

    def changeGroup(self, itemId):
        self._printOverrideError('changeGroup')
        return

    def setDefaultFilter(self):
        self._printOverrideError('setDefaultFilter')
        return

    def setShowOnlyHistoric(self, value):
        self._printOverrideError('setShowOnlyHistoric')
        return

    def setShowOnlyAcquired(self, value):
        self._printOverrideError('setShowOnlyAcquired')
        return

    def setHideOnAnotherVeh(self, value):
        self._printOverrideError('setHideOnAnotherVeh')
        return

    def setShowOnlyProgressionDecals(self, value):
        self._printOverrideError('setShowOnlyProgressionDecals')
        return

    def setShowOnlyEditableStyles(self, value):
        self._printOverrideError('setShowOnlyEditableStyles')
        return

    def onFilterChange(self, index, value):
        self._printOverrideError('onFilterChange')
        return

    def onFormChange(self, index, value):
        self._printOverrideError('onFormChange')
        return

    def onRarityChange(self, index, value):
        self._printOverrideError('onRarityChange')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_enableDefBtnS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_enableDefBtn(value)
        return
