# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class AmmunitionPanelMeta(BaseDAAPIComponent):

    def showRepairDialog(self):
        self._printOverrideError('showRepairDialog')
        return

    def showCustomization(self):
        self._printOverrideError('showCustomization')
        return

    def toRentContinue(self):
        self._printOverrideError('toRentContinue')
        return

    def showChangeNation(self):
        self._printOverrideError('showChangeNation')
        return

    def showEasyTankEquip(self):
        self._printOverrideError('showEasyTankEquip')
        return

    def as_setMaintenanceWarningStateS(self, stateWarning):
        if self._isDAAPIInited():
            return self.flashObject.as_setMaintenanceWarningState(stateWarning)
        return

    def as_highlightEasyTankEquipS(self, isHighlight):
        if self._isDAAPIInited():
            return self.flashObject.as_highlightEasyTankEquip(isHighlight)
        return

    def as_updateVehicleStatusS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateVehicleStatus(data)
        return

    def as_setCustomizationBtnCounterS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCustomizationBtnCounter(value)
        return
