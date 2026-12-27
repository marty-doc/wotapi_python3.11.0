# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StorageViewMeta.py
from gui.Scaleform.framework.entities.View import View

class StorageViewMeta(View):

    def navigateToHangar(self):
        self._printOverrideError('navigateToHangar')
        return

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_selectSectionS(self, sectionIdx):
        if self._isDAAPIInited():
            return self.flashObject.as_selectSection(sectionIdx)
        return

    def as_setButtonCounterS(self, sectionIdx, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setButtonCounter(sectionIdx, value)
        return
