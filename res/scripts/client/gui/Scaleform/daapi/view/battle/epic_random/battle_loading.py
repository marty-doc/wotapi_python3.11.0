# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/epic_random/battle_loading.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.battle_loading import BattleLoading, BattleLoadingTipSetting

class EpicRandomBattleLoading(BattleLoading):

    def _getViewSettingByID(self, settingID):
        result = {}
        if settingID == BattleLoadingTipSetting.OPTIONS.TEXT:
            result.update({'leftTeamTitleLeft': (-418), 
               'rightTeamTitleLeft': 200, 
               'tipTitleTop': 536, 
               'tipBodyTop': 562, 
               'showTableBackground': True, 
               'showTipsBackground': False})
        else:
            result.update({'leftTeamTitleLeft': (-468), 
               'rightTeamTitleLeft': 255, 
               'tipTitleTop': 366, 
               'tipBodyTop': 397, 
               'showTableBackground': False, 
               'showTipsBackground': True})
        return result
