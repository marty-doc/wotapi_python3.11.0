# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.py
from enum import IntEnum
from frameworks.wulf import ViewModel

class StatsValueType(IntEnum):
    INTEGER = 0
    FLOAT = 1


class FunStatsEfficiencyParamModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(FunStatsEfficiencyParamModel, self).__init__(properties=properties, commands=commands)
        return

    def getValue(self):
        return self._getReal(0)

    def setValue(self, value):
        self._setReal(0, value)
        return

    def getParamValueType(self):
        return StatsValueType(self._getNumber(1))

    def setParamValueType(self, value):
        self._setNumber(1, value.value)
        return

    def _initialize(self):
        super(FunStatsEfficiencyParamModel, self)._initialize()
        self._addRealProperty('value', 0.0)
        self._addNumberProperty('paramValueType', StatsValueType.INTEGER.value)
        return
