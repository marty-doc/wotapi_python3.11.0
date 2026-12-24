# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/messenger_view.py
from __future__ import absolute_import
from pve_battle_hud import WidgetType
from messenger.gui.Scaleform.view.battle.messenger_view import BattleMessengerView

class PveBattleMessengerView(BattleMessengerView):

    def handleEnterPressed(self):
        settingsCtrl = self.sessionProvider.dynamic.vseHUDSettings
        if settingsCtrl is not None:
            chatSettings = settingsCtrl.getSettings(WidgetType.CHAT)
            if chatSettings is not None and chatSettings.hide:
                return
        super(PveBattleMessengerView, self).handleEnterPressed()
        return
