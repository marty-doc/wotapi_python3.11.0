# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/stats_efficiency_model.py
from frameworks.wulf import ViewModel

class StatsEfficiencyModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(StatsEfficiencyModel, self).__init__(properties=properties, commands=commands)
        return

    def getDamageDealt(self):
        return self._getNumber(0)

    def setDamageDealt(self, value):
        self._setNumber(0, value)
        return

    def getKills(self):
        return self._getNumber(1)

    def setKills(self, value):
        self._setNumber(1, value)
        return

    def getEarnedXp(self):
        return self._getNumber(2)

    def setEarnedXp(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(StatsEfficiencyModel, self)._initialize()
        self._addNumberProperty('damageDealt', 0)
        self._addNumberProperty('kills', 0)
        self._addNumberProperty('earnedXp', 0)
        return
