# Embedded file name: fun_random/scripts/client/fun_random/gui/sounds/ambients.py
from __future__ import absolute_import
from gui.sounds.ambients import BattleResultsEnv

class FunRandomBattleResultsEnv(BattleResultsEnv):

    def _getLastWinStatus(self):
        _ = super(FunRandomBattleResultsEnv, self)._getLastWinStatus()