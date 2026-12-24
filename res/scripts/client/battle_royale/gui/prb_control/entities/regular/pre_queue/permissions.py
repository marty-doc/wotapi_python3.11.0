# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/permissions.py
from __future__ import absolute_import
from gui.prb_control.entities.base.pre_queue.permissions import PreQueuePermissions
from helpers import time_utils, dependency
from gui.periodic_battles.models import PrimeTimeStatus
from skeletons.gui.game_control import IBattleRoyaleController

class BattleRoyalePermissions(PreQueuePermissions):
    __battleRoyaleController = dependency.descriptor(IBattleRoyaleController)

    def canCreateSquad(self):
        currentSeason = self.__battleRoyaleController.getCurrentSeason()
        status, _, _ = self.__battleRoyaleController.getPrimeTimeStatus()
        if status != PrimeTimeStatus.AVAILABLE:
            return False
        if currentSeason and super(BattleRoyalePermissions, self).canCreateSquad():
            if currentSeason.hasActiveCycle(time_utils.getCurrentLocalServerTimestamp()):
                return True
        return False
