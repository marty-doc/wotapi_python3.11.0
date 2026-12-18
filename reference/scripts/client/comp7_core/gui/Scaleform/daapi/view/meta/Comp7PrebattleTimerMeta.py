# Embedded file name: comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/meta/Comp7PrebattleTimerMeta.py
from gui.Scaleform.daapi.view.battle.shared.battle_timers import PreBattleTimer

class Comp7PrebattleTimerMeta(PreBattleTimer):

    def onReadyBtnClick(self):
        self._printOverrideError('onReadyBtnClick')

    def as_hideInfoS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hideInfo()