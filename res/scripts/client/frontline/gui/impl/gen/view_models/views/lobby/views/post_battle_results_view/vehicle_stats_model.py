# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_results.detailed_stats_parameter_model import DetailedStatsParameterModel
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class FrontlineParamType(Enum):
    ATKOBJECTIVES = 'atkObjectives'
    DEFOBJECTIVES = 'defObjectives'


class VehicleStatsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(VehicleStatsModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicle(self):
        return self._getViewModel(0)

    @staticmethod
    def getVehicleType():
        return VehicleModel

    def getIsGeneralInfo(self):
        return self._getBool(1)

    def setIsGeneralInfo(self, value):
        self._setBool(1, value)
        return

    def getObjectivesReached(self):
        return self._getBool(2)

    def setObjectivesReached(self, value):
        self._setBool(2, value)
        return

    def getObjectivesDestroyed(self):
        return self._getNumber(3)

    def setObjectivesDestroyed(self, value):
        self._setNumber(3, value)
        return

    def getZoneCaptured(self):
        return self._getNumber(4)

    def setZoneCaptured(self, value):
        self._setNumber(4, value)
        return

    def getDetailedStatistics(self):
        return self._getArray(5)

    def setDetailedStatistics(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getDetailedStatisticsType():
        return DetailedStatsParameterModel

    def _initialize(self):
        super(VehicleStatsModel, self)._initialize()
        self._addViewModelProperty('vehicle', VehicleModel())
        self._addBoolProperty('isGeneralInfo', False)
        self._addBoolProperty('objectivesReached', False)
        self._addNumberProperty('objectivesDestroyed', 0)
        self._addNumberProperty('zoneCaptured', 0)
        self._addArrayProperty('detailedStatistics', Array())
        return
