# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/SessionStatsOverviewMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class SessionStatsOverviewMeta(BaseDAAPIComponent):

    def onClickMoreBtn(self):
        self._printOverrideError('onClickMoreBtn')
        return

    def onClickResetBtn(self):
        self._printOverrideError('onClickResetBtn')
        return

    def onClickSettingsBtn(self):
        self._printOverrideError('onClickSettingsBtn')
        return

    def onExpanded(self, value):
        self._printOverrideError('onExpanded')
        return

    def onTabSelected(self, alias):
        self._printOverrideError('onTabSelected')
        return

    def onCounterUpdated(self):
        self._printOverrideError('onCounterUpdated')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setButtonsStateS(self, states):
        if self._isDAAPIInited():
            return self.flashObject.as_setButtonsState(states)
        return

    def as_setHeaderTooltipS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setHeaderTooltip(value)
        return
