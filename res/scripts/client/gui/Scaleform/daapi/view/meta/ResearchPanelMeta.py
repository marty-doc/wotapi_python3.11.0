# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ResearchPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class ResearchPanelMeta(BaseDAAPIComponent):

    def goToResearch(self):
        self._printOverrideError('goToResearch')
        return

    def goToPostProgression(self):
        self._printOverrideError('goToPostProgression')
        return

    def addVehToCompare(self):
        self._printOverrideError('addVehToCompare')
        return

    def as_updateCurrentVehicleS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCurrentVehicle(data)
        return

    def as_setEarnedXPS(self, earnedXP):
        if self._isDAAPIInited():
            return self.flashObject.as_setEarnedXP(earnedXP)
        return

    def as_setEliteS(self, isElite):
        if self._isDAAPIInited():
            return self.flashObject.as_setElite(isElite)
        return

    def as_setIGRLabelS(self, visible, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setIGRLabel(visible, value)
        return

    def as_actionIGRDaysLeftS(self, visible, value):
        if self._isDAAPIInited():
            return self.flashObject.as_actionIGRDaysLeft(visible, value)
        return

    def as_setNavigationEnabledS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setNavigationEnabled(value)
        return

    def as_setModuleUpdateAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setModuleUpdateAvailable(value)
        return
