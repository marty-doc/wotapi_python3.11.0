# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyaleFullStatsMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleRoyaleFullStatsMeta(BaseDAAPIComponent):

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_updateScoreS(self, alive, destroyed, squads):
        if self._isDAAPIInited():
            return self.flashObject.as_updateScore(alive, destroyed, squads)
        return

    def as_updateVehiclesCounterS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateVehiclesCounter(data)
        return
