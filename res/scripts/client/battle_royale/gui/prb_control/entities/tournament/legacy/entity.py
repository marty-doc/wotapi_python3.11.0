# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/legacy/entity.py
from __future__ import absolute_import
from helpers import dependency
from gui.prb_control import prb_getters
from gui.prb_control.settings import FUNCTIONAL_FLAG
from gui.prb_control.entities.base.legacy.entity import LegacyEntryPoint
from skeletons.gui.game_control import IBattleRoyaleTournamentController
from gui.prb_control.items import prb_seqs

class BattleRoyaleTournamentEntryPoint(LegacyEntryPoint):
    __battleRoyaleTournamentController = dependency.descriptor(IBattleRoyaleTournamentController)

    def __init__(self):
        super(BattleRoyaleTournamentEntryPoint, self).__init__(FUNCTIONAL_FLAG.BATTLE_ROYALE)
        return

    def join(self, ctx, callback=None):
        prbID = int(ctx.getID())
        item = prb_seqs.AutoInviteItem(prbID, **prb_getters.getPrebattleAutoInvites().get(prbID, {}))
        self.__battleRoyaleTournamentController.join(item.addInfo)
        return
