# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py
from gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl import BattleStatisticsDataController

class FrontlineBattleStatisticDataControllerMeta(BattleStatisticsDataController):

    def as_updateEpicPlayerStatsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateEpicPlayerStats(data)
        return

    def as_setEpicVehiclesStatsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setEpicVehiclesStats(data)
        return

    def as_updateEpicVehiclesStatsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateEpicVehiclesStats(data)
        return
