# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyaleWinnerCongratsMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class BattleRoyaleWinnerCongratsMeta(BaseDAAPIComponent):

    def playWinSound(self):
        self._printOverrideError('playWinSound')
        return

    def as_setStpCoinsS(self, initial, factor=1, bonus=1):
        if self._isDAAPIInited():
            return self.flashObject.as_setStpCoins(initial, factor, bonus)
        return
