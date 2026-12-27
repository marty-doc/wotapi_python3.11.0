# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMissionsPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class FrontlineMissionsPanelMeta(BaseDAAPIComponent):

    def as_setPrimaryMissionS(self, messageData):
        if self._isDAAPIInited():
            return self.flashObject.as_setPrimaryMission(messageData)
        return

    def as_setNearestHQS(self, index):
        if self._isDAAPIInited():
            return self.flashObject.as_setNearestHQ(index)
        return

    def as_setMissionDescriptionValueS(self, descValue):
        if self._isDAAPIInited():
            return self.flashObject.as_setMissionDescriptionValue(descValue)
        return
