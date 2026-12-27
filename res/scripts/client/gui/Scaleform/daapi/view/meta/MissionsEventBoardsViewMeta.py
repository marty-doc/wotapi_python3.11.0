# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/MissionsEventBoardsViewMeta.py
from gui.Scaleform.daapi.view.lobby.missions.regular.missions_page import ElenMissionView

class MissionsEventBoardsViewMeta(ElenMissionView):

    def openBoardView(self):
        self._printOverrideError('openBoardView')
        return

    def participateClick(self, eventID):
        self._printOverrideError('participateClick')
        return

    def orderClick(self, eventID):
        self._printOverrideError('orderClick')
        return

    def techniqueClick(self, eventID):
        self._printOverrideError('techniqueClick')
        return

    def awardClick(self, eventID):
        self._printOverrideError('awardClick')
        return

    def registrationClick(self, eventID):
        self._printOverrideError('registrationClick')
        return

    def serverClick(self, eventID, server):
        self._printOverrideError('serverClick')
        return

    def expand(self, id, value):
        self._printOverrideError('expand')
        return

    def as_setMaintenanceS(self, visible, message1, message2, buttonLabel):
        if self._isDAAPIInited():
            return self.flashObject.as_setMaintenance(visible, message1, message2, buttonLabel)
        return

    def as_setPlayFadeInTweenEnabledS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlayFadeInTweenEnabled(value)
        return
