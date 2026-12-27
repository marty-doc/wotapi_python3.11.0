# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyaleTimersPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleRoyaleTimersPanelMeta(BaseDAAPIComponent):

    def as_setIsReplayS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setIsReplay(value)
        return

    def as_setRespawnTimeS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_setRespawnTime(time)
        return

    def as_setAirDropTimeS(self, time):
        if self._isDAAPIInited():
            return self.flashObject.as_setAirDropTime(time)
        return
