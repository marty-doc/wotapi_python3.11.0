# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesIntroMeta.py
from gui.Scaleform.framework.entities.View import View

class RankedBattlesIntroMeta(View):

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def onAcceptClick(self):
        self._printOverrideError('onAcceptClick')
        return

    def onDetailedClick(self):
        self._printOverrideError('onDetailedClick')
        return

    def onPlayVideoClick(self):
        self._printOverrideError('onPlayVideoClick')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setAlertMessageBlockDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setAlertMessageBlockData(data)
        return

    def as_setBeforeSeasonBlockDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setBeforeSeasonBlockData(data)
        return
