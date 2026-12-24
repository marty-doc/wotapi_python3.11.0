# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/BattleHintProgressDefenceMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleHintProgressDefenceMeta(BaseDAAPIComponent):

    def as_updateProgressS(self, value, progressValue, pointsLeft):
        if self._isDAAPIInited():
            return self.flashObject.as_updateProgress(value, progressValue, pointsLeft)
        return

    def as_updateHealthPointsS(self, nextWavePoints):
        if self._isDAAPIInited():
            return self.flashObject.as_updateHealthPoints(nextWavePoints)
        return

    def as_updateVehiclesS(self, vehicles):
        if self._isDAAPIInited():
            return self.flashObject.as_updateVehicles(vehicles)
        return

    def as_handleAsReplayS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_handleAsReplay()
        return
