# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/utils.py
from __future__ import absolute_import
from battle_royale.gui.impl.gen.view_models.views.lobby.enums import SubMode, CoinType
from battle_royale.gui.impl.lobby.views.states import BattleRoyaleBattleResultsState
from gui.Scaleform.lobby_entry import getLobbyStateMachine
from helpers import dependency
from skeletons.gui.game_control import IBattleRoyaleController

def isBattleResultsStateEntered():
    state = getLobbyStateMachine().getStateByCls(BattleRoyaleBattleResultsState)
    return state and state.isEntered()


@dependency.replace_none_kwargs(battleRoyaleController=IBattleRoyaleController)
def setEventInfo(model, battleRoyaleController=None):
    if battleRoyaleController.isStPatrick():
        subMode = SubMode.STPATRICK
        coinType = CoinType.STPCOIN
    else:
        subMode = SubMode.DEFAULT
        coinType = CoinType.BRCOIN
    model.setSubMode(subMode)
    model.setCoinType(coinType)
    return
