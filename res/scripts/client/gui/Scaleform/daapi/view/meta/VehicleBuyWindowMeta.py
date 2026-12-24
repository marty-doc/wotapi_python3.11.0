# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class VehicleBuyWindowMeta(AbstractWindowView):

    def submit(self, data):
        self._printOverrideError('submit')
        return

    def stateChange(self, data):
        self._printOverrideError('stateChange')
        return

    def selectTab(self, tabIndex):
        self._printOverrideError('selectTab')
        return

    def onTradeInClearVehicle(self):
        self._printOverrideError('onTradeInClearVehicle')
        return

    def as_setGoldS(self, gold):
        if self._isDAAPIInited():
            return self.flashObject.as_setGold(gold)
        return

    def as_setCreditsS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCredits(value)
        return

    def as_setInitDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(data)
        return

    def as_updateTradeOffVehicleS(self, vehicleBuyTradeOffVo):
        if self._isDAAPIInited():
            return self.flashObject.as_updateTradeOffVehicle(vehicleBuyTradeOffVo)
        return

    def as_setTradeInWarningMessagegeS(self, message):
        if self._isDAAPIInited():
            return self.flashObject.as_setTradeInWarningMessagege(message)
        return

    def as_setStateS(self, academyEnabled, schoolEnabled, freeEnabled, submitEnabled):
        if self._isDAAPIInited():
            return self.flashObject.as_setState(academyEnabled, schoolEnabled, freeEnabled, submitEnabled)
        return
