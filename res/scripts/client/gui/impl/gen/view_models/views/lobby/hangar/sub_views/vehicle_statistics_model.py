# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistics_model.py
from frameworks.wulf import Map, ViewModel
from gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_statistic_model import VehicleStatisticModel

class VehicleStatisticsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(VehicleStatisticsModel, self).__init__(properties=properties, commands=commands)
        return

    def getStatistics(self):
        return self._getMap(0)

    def setStatistics(self, value):
        self._setMap(0, value)
        return

    @staticmethod
    def getStatisticsType():
        return (unicode, VehicleStatisticModel)

    def _initialize(self):
        super(VehicleStatisticsModel, self)._initialize()
        self._addMapProperty('statistics', Map(unicode, VehicleStatisticModel))
        return
