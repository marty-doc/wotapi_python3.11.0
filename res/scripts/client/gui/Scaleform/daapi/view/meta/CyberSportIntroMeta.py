# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/CyberSportIntroMeta.py
from gui.Scaleform.daapi.view.lobby.rally.BaseRallyIntroView import BaseRallyIntroView

class CyberSportIntroMeta(BaseRallyIntroView):

    def requestVehicleSelection(self):
        self._printOverrideError('requestVehicleSelection')
        return

    def startAutoMatching(self):
        self._printOverrideError('startAutoMatching')
        return

    def showSelectorPopup(self):
        self._printOverrideError('showSelectorPopup')
        return

    def showStaticTeamStaff(self):
        self._printOverrideError('showStaticTeamStaff')
        return

    def as_setSelectedVehicleS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setSelectedVehicle(data)
        return

    def as_setTextsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setTexts(data)
        return

    def as_setNoVehiclesS(self, warnTooltip):
        if self._isDAAPIInited():
            return self.flashObject.as_setNoVehicles(warnTooltip)
        return
