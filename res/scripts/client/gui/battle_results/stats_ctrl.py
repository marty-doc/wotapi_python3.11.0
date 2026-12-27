# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_results/stats_ctrl.py
import typing
from collections import namedtuple
from frameworks.wulf import ViewModel
if typing.TYPE_CHECKING:
    from gui.battle_results.reusable import _ReusableInfo
    BattleResultsModelType = typing.TypeVar('BattleResultsModelType', bound=ViewModel)
    TooltipModelType = typing.TypeVar('TooltipModelType', bound=ViewModel)
BattleResults = namedtuple('BattleResults', ('results', 'reusable'))

class IBattleResultStatsCtrl(object):
    CTRL_IMPL_TYPE_GAMEFACE = 0
    CTRL_IMPL_TYPE_FLASH = 1

    def clear(self):
        raise NotImplementedError
        return

    @property
    def ctrlImplType(self):
        return self.CTRL_IMPL_TYPE_FLASH

    def setResults(self, results, reusable):
        raise NotImplementedError
        return

    def getResults(self):
        return

    def getVO(self):
        raise NotImplementedError
        return

    def onResultsPosted(self, arenaUniqueID):
        raise NotImplementedError
        return

    @staticmethod
    def onShowResults(arenaUniqueID):
        raise NotImplementedError
        return

    @classmethod
    def representativeArenaBonusType(cls):
        return
