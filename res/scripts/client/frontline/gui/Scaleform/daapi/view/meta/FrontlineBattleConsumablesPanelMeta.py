# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py
from gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta import ConsumablesPanelMeta

class FrontlineBattleConsumablesPanelMeta(ConsumablesPanelMeta):

    def as_addEpicBattleEquipmentSlotS(self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, isTooltipSpecial, tooltipText, animation):
        if self._isDAAPIInited():
            return self.flashObject.as_addEpicBattleEquipmentSlot(idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, isTooltipSpecial, tooltipText, animation)
        return

    def as_updateLockedInformationS(self, idx, lockedID, tooltipStr, isSlotEmpty):
        if self._isDAAPIInited():
            return self.flashObject.as_updateLockedInformation(idx, lockedID, tooltipStr, isSlotEmpty)
        return

    def as_updateLevelInformationS(self, idx, level):
        if self._isDAAPIInited():
            return self.flashObject.as_updateLevelInformation(idx, level)
        return

    def as_showPossibleStacksS(self, idx, stack):
        if self._isDAAPIInited():
            return self.flashObject.as_showPossibleStacks(idx, stack)
        return

    def as_updateStacksS(self, idx, stack):
        if self._isDAAPIInited():
            return self.flashObject.as_updateStacks(idx, stack)
        return
