# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/SessionStatsSettingsMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class SessionStatsSettingsMeta(BaseDAAPIComponent):

    def onClickApplyBtn(self):
        self._printOverrideError('onClickApplyBtn')
        return

    def onClickBackBtn(self):
        self._printOverrideError('onClickBackBtn')
        return

    def onClickResetBtn(self):
        self._printOverrideError('onClickResetBtn')
        return

    def onSettingsInputChanged(self, identifier, value):
        self._printOverrideError('onSettingsInputChanged')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setControlsStateS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setControlsState(data)
        return

    def as_setBattleSettingsStatusS(self, value, showWarning):
        if self._isDAAPIInited():
            return self.flashObject.as_setBattleSettingsStatus(value, showWarning)
        return
