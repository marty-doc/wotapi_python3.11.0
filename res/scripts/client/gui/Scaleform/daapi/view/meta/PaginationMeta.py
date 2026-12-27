# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PaginationMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class PaginationMeta(BaseDAAPIComponent):

    def showPage(self, dir):
        self._printOverrideError('showPage')
        return

    def as_setPageS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setPage(value)
        return

    def as_setEnabledS(self, leftEnabled, rightEnabled):
        if self._isDAAPIInited():
            return self.flashObject.as_setEnabled(leftEnabled, rightEnabled)
        return
