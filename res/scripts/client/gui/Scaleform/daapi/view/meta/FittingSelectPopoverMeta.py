# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py
from gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView import SmartPopOverView

class FittingSelectPopoverMeta(SmartPopOverView):

    def setVehicleModule(self, newId, oldId, isRemove):
        self._printOverrideError('setVehicleModule')
        return

    def upgradeVehicleModule(self, moduleId):
        self._printOverrideError('upgradeVehicleModule')
        return

    def showModuleInfo(self, moduleId):
        self._printOverrideError('showModuleInfo')
        return

    def setAutoRearm(self, autoRearm):
        self._printOverrideError('setAutoRearm')
        return

    def buyVehicleModule(self, moduleId):
        self._printOverrideError('buyVehicleModule')
        return

    def setCurrentTab(self, tabIndex):
        self._printOverrideError('setCurrentTab')
        return

    def listOverlayClosed(self):
        self._printOverrideError('listOverlayClosed')
        return

    def onManageBattleAbilitiesClicked(self):
        self._printOverrideError('onManageBattleAbilitiesClicked')
        return

    def as_updateS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_update(data)
        return
