# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class ConfirmExchangeDialogMeta(AbstractWindowView):

    def exchange(self, goldValue):
        self._printOverrideError('exchange')
        return

    def onSelectedAmountChanged(self, goldValue, needItemsValue):
        self._printOverrideError('onSelectedAmountChanged')
        return

    def openDiscountInfoPage(self):
        self._printOverrideError('openDiscountInfoPage')
        return

    def as_updateS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_update(data)
        return

    def as_setExchangeValuesS(self, goldValue, needItemsValue, discountsAmountApplied):
        if self._isDAAPIInited():
            return self.flashObject.as_setExchangeValues(goldValue, needItemsValue, discountsAmountApplied)
        return
