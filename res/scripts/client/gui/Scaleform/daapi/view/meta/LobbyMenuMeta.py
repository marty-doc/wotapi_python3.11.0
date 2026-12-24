# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/LobbyMenuMeta.py
from gui.Scaleform.framework.entities.View import View

class LobbyMenuMeta(View):

    def settingsClick(self):
        self._printOverrideError('settingsClick')
        return

    def cancelClick(self):
        self._printOverrideError('cancelClick')
        return

    def refuseTraining(self):
        self._printOverrideError('refuseTraining')
        return

    def logoffClick(self):
        self._printOverrideError('logoffClick')
        return

    def quitClick(self):
        self._printOverrideError('quitClick')
        return

    def postClick(self):
        self._printOverrideError('postClick')
        return

    def onCounterNeedUpdate(self):
        self._printOverrideError('onCounterNeedUpdate')
        return

    def onEscapePress(self):
        self._printOverrideError('onEscapePress')
        return

    def manualClick(self):
        self._printOverrideError('manualClick')
        return

    def showLegal(self):
        self._printOverrideError('showLegal')
        return

    def toReportContent(self):
        self._printOverrideError('toReportContent')
        return

    def as_setVersionMessageS(self, message):
        if self._isDAAPIInited():
            return self.flashObject.as_setVersionMessage(message)
        return

    def as_setCounterS(self, counters):
        if self._isDAAPIInited():
            return self.flashObject.as_setCounter(counters)
        return

    def as_removeCounterS(self, counters):
        if self._isDAAPIInited():
            return self.flashObject.as_removeCounter(counters)
        return

    def as_setPostButtonIconsS(self, iconClose, iconOpen):
        if self._isDAAPIInited():
            return self.flashObject.as_setPostButtonIcons(iconClose, iconOpen)
        return

    def as_setPostButtonVisibleS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_setPostButtonVisible(isVisible)
        return

    def as_showManualButtonS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_showManualButton(value)
        return

    def as_setManualButtonIconS(self, icon):
        if self._isDAAPIInited():
            return self.flashObject.as_setManualButtonIcon(icon)
        return

    def as_setMenuStateS(self, state):
        if self._isDAAPIInited():
            return self.flashObject.as_setMenuState(state)
        return

    def as_setCopyrightS(self, copyrightVal, reportContent, legalInfo):
        if self._isDAAPIInited():
            return self.flashObject.as_setCopyright(copyrightVal, reportContent, legalInfo)
        return

    def as_showVersionS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_showVersion(value)
        return
