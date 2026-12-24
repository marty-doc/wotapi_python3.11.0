# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/battle/battle_loading.py
from __future__ import absolute_import
from account_helpers.settings_core.options import BattleLoadingTipSetting
from gui.Scaleform.daapi.view.battle.shared.battle_loading import BattleLoading

class FepBattleLoading(BattleLoading):

    def _getSettingsID(self, loadingInfo, tip):
        if tip is not None and tip.isValid():
            return self.settingsCore.options.getSetting(loadingInfo).getSettingID(isVisualOnly=True)
        else:
            return BattleLoadingTipSetting.OPTIONS.MINIMAP
