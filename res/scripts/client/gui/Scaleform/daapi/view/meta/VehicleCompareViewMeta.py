# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py
from gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta import VehicleCompareCommonViewMeta

class VehicleCompareViewMeta(VehicleCompareCommonViewMeta):

    def onGoToPreviewClick(self, index):
        self._printOverrideError('onGoToPreviewClick')
        return

    def onGoToHangarClick(self, vehicleID):
        self._printOverrideError('onGoToHangarClick')
        return

    def onSelectModulesClick(self, vehicleID, index):
        self._printOverrideError('onSelectModulesClick')
        return

    def onParamDeltaRequested(self, index, paramID):
        self._printOverrideError('onParamDeltaRequested')
        return

    def onCrewLevelChanged(self, index, crewLevelID):
        self._printOverrideError('onCrewLevelChanged')
        return

    def onRemoveVehicle(self, index):
        self._printOverrideError('onRemoveVehicle')
        return

    def onRevertVehicle(self, index):
        self._printOverrideError('onRevertVehicle')
        return

    def onRemoveAllVehicles(self):
        self._printOverrideError('onRemoveAllVehicles')
        return

    def as_setParamsDeltaS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setParamsDelta(data)
        return

    def as_setVehicleParamsDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setVehicleParamsData(data)
        return

    def as_getVehiclesDPS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_getVehiclesDP()
        return

    def as_setVehiclesCountTextS(self, text):
        if self._isDAAPIInited():
            return self.flashObject.as_setVehiclesCountText(text)
        return
