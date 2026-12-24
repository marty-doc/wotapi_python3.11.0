# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PrequeueWindowMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class PrequeueWindowMeta(AbstractWindowView):

    def requestToEnqueue(self):
        self._printOverrideError('requestToEnqueue')
        return

    def requestToLeave(self):
        self._printOverrideError('requestToLeave')
        return

    def showFAQWindow(self):
        self._printOverrideError('showFAQWindow')
        return

    def isEnqueueBtnEnabled(self):
        self._printOverrideError('isEnqueueBtnEnabled')
        return

    def isLeaveBtnEnabled(self):
        self._printOverrideError('isLeaveBtnEnabled')
        return

    def as_enableLeaveBtnS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_enableLeaveBtn(value)
        return

    def as_enableEnqueueBtnS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_enableEnqueueBtn(value)
        return
