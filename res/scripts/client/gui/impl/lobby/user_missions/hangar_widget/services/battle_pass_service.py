# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/battle_pass_service.py
from __future__ import absolute_import
import Event
from gui.impl.lobby.user_missions.hangar_widget.services import IBattlePassService
from gui.impl.lobby.user_missions.hangar_widget.services.service_events import ServiceEvents
from gui.prb_control.dispatcher import g_prbLoader
from helpers import dependency
from skeletons.gui.game_control import IBattlePassController

class BattlePassService(IBattlePassService, ServiceEvents):
    __battlePassController = dependency.descriptor(IBattlePassController)

    def __init__(self):
        super(BattlePassService, self).__init__()
        self.onBattlePassChanged = Event.Event()
        self.startServiceEvents()
        return

    def onPrbEntitySwitched(self):
        self._onBattlePassEvent()
        return

    def isVisible(self):
        isVisible = not self.__battlePassController.isDisabled()
        isVisible &= self._isValidBattleTypeForBattlePass()
        return isVisible

    def startListening(self):
        self.startGlobalListening()
        self.__battlePassController.onBattlePassSettingsChange += self._onBattlePassEvent
        self.__battlePassController.onSeasonStateChanged += self._onBattlePassEvent
        return

    def stopListening(self):
        self.stopGlobalListening()
        self.__battlePassController.onBattlePassSettingsChange -= self._onBattlePassEvent
        self.__battlePassController.onSeasonStateChanged -= self._onBattlePassEvent
        return

    def finalize(self):
        self.stopListening()
        self.stopServiceEvents()
        self.onBattlePassChanged.clear()
        return

    def _isValidBattleTypeForBattlePass(self):
        prbDispatcher = g_prbLoader.getDispatcher()
        if prbDispatcher is None:
            return False
        else:
            prbEntity = prbDispatcher.getEntity()
            if prbEntity is None:
                return False
            return self.__battlePassController.isValidBattleType(prbEntity)

    def _onBattlePassEvent(self, *_):
        self.onBattlePassChanged()
        return
