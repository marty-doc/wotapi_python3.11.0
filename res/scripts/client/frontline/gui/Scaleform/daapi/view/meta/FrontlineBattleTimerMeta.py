# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleTimerMeta.py
from gui.Scaleform.daapi.view.battle.shared.battle_timers import BattleTimer

class FrontlineBattleTimerMeta(BattleTimer):

    def as_setTotalTimeWithSecondsS(self, minutes, seconds, timeFactor):
        if self._isDAAPIInited():
            return self.flashObject.as_setTotalTimeWithSeconds(minutes, seconds, timeFactor)
        return

    def as_enableOvertimeS(self, enabled):
        if self._isDAAPIInited():
            return self.flashObject.as_enableOvertime(enabled)
        return
