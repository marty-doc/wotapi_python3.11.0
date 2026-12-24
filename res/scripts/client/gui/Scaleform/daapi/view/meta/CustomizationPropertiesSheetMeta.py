# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/CustomizationPropertiesSheetMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class CustomizationPropertiesSheetMeta(BaseDAAPIComponent):

    def onActionBtnClick(self, actionType, actionData):
        self._printOverrideError('onActionBtnClick')
        return

    def elementControlsHide(self):
        self._printOverrideError('elementControlsHide')
        return

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def registerInscriptionController(self, inscriptionController, inputLines):
        self._printOverrideError('registerInscriptionController')
        return

    def as_setDataAndShowS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setDataAndShow(data)
        return

    def as_setArrowsStatesS(self, left, right):
        if self._isDAAPIInited():
            return self.flashObject.as_setArrowsStates(left, right)
        return

    def as_hideS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hide()
        return
