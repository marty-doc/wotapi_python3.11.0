# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/battle_results/composer.py
from __future__ import absolute_import
from collections import namedtuple
from grinch_progression.gui.shared.event_dispatcher import showGrinchResultsView
from gui.battle_results.composer import RegularStatsComposer
BattleResult = namedtuple('BattleResult', ('results', 'reusable'))

class GrinchBattleStatsComposer(RegularStatsComposer):

    def __init__(self, reusable):
        super(GrinchBattleStatsComposer, self).__init__(reusable)
        self._results = None
        return

    def setResults(self, results, reusable):
        self._results = BattleResult(results=results, reusable=reusable)
        return

    def getVO(self):
        return self._results

    @staticmethod
    def onShowResults(arenaUniqueID):
        return

    @staticmethod
    def onResultsPosted(arenaUniqueID):
        showGrinchResultsView(arenaUniqueID)
        return
