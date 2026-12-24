# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/GunStacksIndicatorsMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class GunStacksIndicatorsMeta(BaseDAAPIComponent):

    def as_setVisibleS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setVisible(value)
        return

    def as_setBonusS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setBonus(value)
        return

    def as_setProgressS(self, idx, percent):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(idx, percent)
        return

    def as_setProgressAsPercentS(self, idx, percent):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgressAsPercent(idx, percent)
        return
