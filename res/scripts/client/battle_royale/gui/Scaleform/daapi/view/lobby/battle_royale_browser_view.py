# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_royale_browser_view.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.shared.web_view import WebView
from helpers import dependency
from skeletons.gui.game_control import IBattleRoyaleController
from web.web_client_api.battle_royale import createBattleRoyaleWebHanlders

class BattleRoyaleBrowserView(WebView):
    __battleRoyaleController = dependency.descriptor(IBattleRoyaleController)

    def webHandlers(self):
        return createBattleRoyaleWebHanlders()

    def _populate(self):
        super(BattleRoyaleBrowserView, self)._populate()
        self.__battleRoyaleController.onUpdated += self.__onSettingsChange
        return

    def _dispose(self):
        super(BattleRoyaleBrowserView, self)._dispose()
        self.__battleRoyaleController.onUpdated -= self.__onSettingsChange
        return

    def __onSettingsChange(self, diff):
        if not self.__battleRoyaleController.isEnabled():
            self.destroy()
        return
