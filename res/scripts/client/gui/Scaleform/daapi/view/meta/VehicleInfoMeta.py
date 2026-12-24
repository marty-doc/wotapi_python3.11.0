# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehicleInfoMeta.py
from gui.Scaleform.framework.entities.abstract.AbstractWindowView import AbstractWindowView

class VehicleInfoMeta(AbstractWindowView):

    def getVehicleInfo(self):
        self._printOverrideError('getVehicleInfo')
        return

    def onCancelClick(self):
        self._printOverrideError('onCancelClick')
        return

    def addToCompare(self):
        self._printOverrideError('addToCompare')
        return

    def changeNation(self):
        self._printOverrideError('changeNation')
        return

    def as_setVehicleInfoS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setVehicleInfo(data)
        return

    def as_setCompareButtonDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setCompareButtonData(data)
        return

    def as_setChangeNationButtonDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setChangeNationButtonData(data)
        return
