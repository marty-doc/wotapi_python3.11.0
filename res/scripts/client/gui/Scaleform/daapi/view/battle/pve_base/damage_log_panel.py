# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/damage_log_panel.py
from __future__ import absolute_import
from account_helpers.settings_core.settings_constants import GRAPHICS
from gui.Scaleform.daapi.view.battle.shared.damage_log_panel import DamageLogPanel

class PveDamageLogPanel(DamageLogPanel):

    def _invalidatePanelVisibility(self):
        if self._isFullStatsShown or self._isWinnerScreenShown:
            return
        if not self._isVisible:
            self._isVisible = True
            self._setSettings(self._isVisible, bool(self.settingsCore.getSetting(GRAPHICS.COLOR_BLIND)))
        return
