# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_platoon_presenter.py
from __future__ import absolute_import
from skeletons.gui.game_control import IBattleRoyaleController
from gui.impl.lobby.page.platoon_presenter import PlatoonPresenter
from helpers import dependency

class BattleRoyalePlatoonPresenter(PlatoonPresenter):
    __battleRoyaleController = dependency.descriptor(IBattleRoyaleController)

    def _getEvents(self):
        return super(BattleRoyalePlatoonPresenter, self)._getEvents() + (
         (
          self.__battleRoyaleController.onPrimeTimeStatusUpdated, self.__update),)

    def __update(self, *_):
        self._onUpdatePlatoon()
        return
