# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/TrainingFormMeta.py
from gui.Scaleform.framework.entities.View import View

class TrainingFormMeta(View):

    def joinTrainingRequest(self, id, prbClusterId):
        self._printOverrideError('joinTrainingRequest')
        return

    def createTrainingRequest(self):
        self._printOverrideError('createTrainingRequest')
        return

    def onEscape(self):
        self._printOverrideError('onEscape')
        return

    def onLeave(self):
        self._printOverrideError('onLeave')
        return

    def as_setInfoS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInfo(data)
        return

    def as_setListS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setList(data)
        return
