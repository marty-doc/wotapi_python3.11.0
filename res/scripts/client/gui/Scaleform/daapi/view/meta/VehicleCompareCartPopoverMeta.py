# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareCartPopoverMeta.py
from gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView import SmartPopOverView

class VehicleCompareCartPopoverMeta(SmartPopOverView):

    def remove(self, id):
        self._printOverrideError('remove')
        return

    def removeAll(self):
        self._printOverrideError('removeAll')
        return

    def gotoCompareView(self):
        self._printOverrideError('gotoCompareView')
        return

    def as_setInitDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(data)
        return

    def as_getDPS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_getDP()
        return

    def as_updateToCmpBtnPropsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateToCmpBtnProps(data)
        return

    def as_updateClearBtnPropsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateClearBtnProps(data)
        return
