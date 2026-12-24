# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryBlueprintsViewMeta.py
from gui.Scaleform.daapi.view.lobby.storage.vehicle_view import VehicleView

class StorageCategoryBlueprintsViewMeta(VehicleView):

    def navigateToBlueprintScreen(self, itemId):
        self._printOverrideError('navigateToBlueprintScreen')
        return

    def selectConvertible(self, value):
        self._printOverrideError('selectConvertible')
        return

    def as_updateIntelligenceDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateIntelligenceData(data)
        return

    def as_updateNationalFragmentsS(self, fragments):
        if self._isDAAPIInited():
            return self.flashObject.as_updateNationalFragments(fragments)
        return

    def as_updateCanConvertS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_updateCanConvert(value)
        return
