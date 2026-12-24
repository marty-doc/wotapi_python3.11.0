# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model import SimpleStatsParameterModel

class DetailedStatsParameterModel(SimpleStatsParameterModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(DetailedStatsParameterModel, self).__init__(properties=properties, commands=commands)
        return

    def getDetails(self):
        return self._getArray(4)

    def setDetails(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getDetailsType():
        return SimpleStatsParameterModel

    def _initialize(self):
        super(DetailedStatsParameterModel, self)._initialize()
        self._addArrayProperty('details', Array())
        return
