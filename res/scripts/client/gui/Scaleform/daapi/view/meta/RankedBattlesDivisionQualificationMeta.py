# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesDivisionQualificationMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class RankedBattlesDivisionQualificationMeta(BaseDAAPIComponent):

    def as_setQualificationEfficiencyDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setQualificationEfficiencyData(data)
        return

    def as_setQualificationStepsDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setQualificationStepsData(data)
        return

    def as_setQualificationDataS(self, imageSrcSmall, imageSrcBig, isFirstEnter):
        if self._isDAAPIInited():
            return self.flashObject.as_setQualificationData(imageSrcSmall, imageSrcBig, isFirstEnter)
        return

    def as_setQualificationProgressS(self, progressTextSmall, progressTextBig, isCompleted, descr):
        if self._isDAAPIInited():
            return self.flashObject.as_setQualificationProgress(progressTextSmall, progressTextBig, isCompleted, descr)
        return
