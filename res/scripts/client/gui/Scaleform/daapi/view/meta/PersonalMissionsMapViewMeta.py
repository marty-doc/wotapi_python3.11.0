# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionsMapViewMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class PersonalMissionsMapViewMeta(BaseDAAPIComponent):

    def onRegionClick(self, id):
        self._printOverrideError('onRegionClick')
        return

    def as_setPlanDataS(self, planData):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlanData(planData)
        return

    def as_getPmTypeS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_getPmType()
        return
