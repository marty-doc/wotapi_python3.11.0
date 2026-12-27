# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py
from gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView import BaseRallyRoomView

class FortClanBattleRoomMeta(BaseRallyRoomView):

    def onTimerAlert(self):
        self._printOverrideError('onTimerAlert')
        return

    def openConfigureWindow(self):
        self._printOverrideError('openConfigureWindow')
        return

    def toggleRoomStatus(self):
        self._printOverrideError('toggleRoomStatus')
        return

    def onFiltersChange(self, slotIndex, filters):
        self._printOverrideError('onFiltersChange')
        return

    def resetFilters(self, slotIndex):
        self._printOverrideError('resetFilters')
        return

    def onUnfrozenVehicleSlotClick(self, slotIndex):
        self._printOverrideError('onUnfrozenVehicleSlotClick')
        return

    def as_updateTeamHeaderTextS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_updateTeamHeaderText(value)
        return

    def as_setBattleRoomDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setBattleRoomData(data)
        return

    def as_updateReadyStatusS(self, mineValue, enemyValue):
        if self._isDAAPIInited():
            return self.flashObject.as_updateReadyStatus(mineValue, enemyValue)
        return

    def as_updateReadyDirectionsS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_updateReadyDirections(value)
        return

    def as_setConfigureButtonStateS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setConfigureButtonState(data)
        return

    def as_setTimerDeltaS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setTimerDelta(data)
        return

    def as_setDirectionS(self, value, animationNotAvailable):
        if self._isDAAPIInited():
            return self.flashObject.as_setDirection(value, animationNotAvailable)
        return

    def as_setReservesEnabledS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setReservesEnabled(data)
        return

    def as_setReservesDataS(self, reservesData):
        if self._isDAAPIInited():
            return self.flashObject.as_setReservesData(reservesData)
        return

    def as_setOpenedS(self, buttonLabel, statusLabel, tooltipLabel):
        if self._isDAAPIInited():
            return self.flashObject.as_setOpened(buttonLabel, statusLabel, tooltipLabel)
        return

    def as_setTableHeaderS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setTableHeader(data)
        return

    def as_setFiltersDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setFiltersData(data)
        return
