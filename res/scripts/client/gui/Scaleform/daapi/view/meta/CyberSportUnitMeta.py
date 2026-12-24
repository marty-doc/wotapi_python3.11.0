# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py
from gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView import BaseRallyRoomView

class CyberSportUnitMeta(BaseRallyRoomView):

    def toggleFreezeRequest(self):
        self._printOverrideError('toggleFreezeRequest')
        return

    def toggleStatusRequest(self):
        self._printOverrideError('toggleStatusRequest')
        return

    def showSettingsRoster(self, vaue):
        self._printOverrideError('showSettingsRoster')
        return

    def resultRosterSlotsSettings(self, value):
        self._printOverrideError('resultRosterSlotsSettings')
        return

    def cancelRosterSlotsSettings(self):
        self._printOverrideError('cancelRosterSlotsSettings')
        return

    def lockSlotRequest(self, slotIndex):
        self._printOverrideError('lockSlotRequest')
        return

    def as_updateSlotSettingsS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_updateSlotSettings(value)
        return

    def as_closeSlotS(self, slotIdx, cost, slotsLabel):
        if self._isDAAPIInited():
            return self.flashObject.as_closeSlot(slotIdx, cost, slotsLabel)
        return

    def as_openSlotS(self, slotIdx, canBeTaken, slotsLabel, compatibleVehiclesCount):
        if self._isDAAPIInited():
            return self.flashObject.as_openSlot(slotIdx, canBeTaken, slotsLabel, compatibleVehiclesCount)
        return

    def as_lockUnitS(self, isLocked, slotsLabel):
        if self._isDAAPIInited():
            return self.flashObject.as_lockUnit(isLocked, slotsLabel)
        return

    def as_setOpenedS(self, isOpened, statusLabel):
        if self._isDAAPIInited():
            return self.flashObject.as_setOpened(isOpened, statusLabel)
        return

    def as_setTotalLabelS(self, hasTotalLevelError, totalLevelLabel, totalLevel):
        if self._isDAAPIInited():
            return self.flashObject.as_setTotalLabel(hasTotalLevelError, totalLevelLabel, totalLevel)
        return

    def as_setPlayerCountLblS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayerCountLbl(value)
        return
