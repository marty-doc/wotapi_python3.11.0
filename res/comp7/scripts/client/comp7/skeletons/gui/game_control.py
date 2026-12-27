# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/skeletons/gui/game_control.py
from __future__ import absolute_import
import typing
from skeletons.gui.game_control import IGameController
if typing.TYPE_CHECKING:
    from typing import Dict
    from Event import Event
    from comp7.gui.game_control.comp7_weekly_quests_controller import _Comp7WeeklyQuests
    from gui.ranked_battles.ranked_models import Rank

class IComp7ShopController(IGameController):
    onDataUpdated = None
    onShopStateChanged = None

    @property
    def isShopEnabled(self):
        raise NotImplementedError
        return

    def getProducts(self):
        raise NotImplementedError
        return

    def buyProduct(self, productCode):
        raise NotImplementedError
        return

    def hasNewProducts(self, rank):
        raise NotImplementedError
        return

    def hasNewDiscounts(self, newRank):
        raise NotImplementedError
        return

    def validateCachedProducts(self):
        raise NotImplementedError
        return


class IComp7WeeklyQuestsController(IGameController):
    onWeeklyQuestsUpdated = None

    def getQuests(self):
        raise NotImplementedError
        return
