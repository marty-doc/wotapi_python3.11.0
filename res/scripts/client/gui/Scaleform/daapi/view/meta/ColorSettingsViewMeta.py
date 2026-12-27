# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ColorSettingsViewMeta.py
from gui.Scaleform.framework.entities.View import View

class ColorSettingsViewMeta(View):

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def onApply(self, diff):
        self._printOverrideError('onApply')
        return

    def onReset(self):
        self._printOverrideError('onReset')
        return

    def onSettingsChange(self, settingName, settingValue):
        self._printOverrideError('onSettingsChange')
        return

    def onTabSelected(self, selectedTab):
        self._printOverrideError('onTabSelected')
        return

    def setViewWidth(self, value):
        self._printOverrideError('setViewWidth')
        return

    def moveSpace(self, x, y, delta):
        self._printOverrideError('moveSpace')
        return

    def as_initDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_initData(data)
        return

    def as_updateDataS(self, selectedTab, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateData(selectedTab, data)
        return
