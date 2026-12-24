# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/mode_performance_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class PerformanceRiskEnum(Enum):
    LOWRISK = 'lowRisk'
    MEDIUMRISK = 'mediumRisk'
    HIGHRISK = 'highRisk'


class ModePerformanceModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ModePerformanceModel, self).__init__(properties=properties, commands=commands)
        return

    def getShowPerfRisk(self):
        return self._getBool(0)

    def setShowPerfRisk(self, value):
        self._setBool(0, value)
        return

    def getPerformanceRisk(self):
        return PerformanceRiskEnum(self._getString(1))

    def setPerformanceRisk(self, value):
        self._setString(1, value.value)
        return

    def _initialize(self):
        super(ModePerformanceModel, self)._initialize()
        self._addBoolProperty('showPerfRisk', False)
        self._addStringProperty('performanceRisk')
        return
