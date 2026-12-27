# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_player_stats_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.battle.prebattle_highlights.stats_parameter_model import StatsParameterModel

class PrebattleHighlightsPlayerStatsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PrebattleHighlightsPlayerStatsModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehId(self):
        return self._getNumber(0)

    def setVehId(self, value):
        self._setNumber(0, value)
        return

    def getStatsParams(self):
        return self._getArray(1)

    def setStatsParams(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getStatsParamsType():
        return StatsParameterModel

    def _initialize(self):
        super(PrebattleHighlightsPlayerStatsModel, self)._initialize()
        self._addNumberProperty('vehId', 0)
        self._addArrayProperty('statsParams', Array())
        return
