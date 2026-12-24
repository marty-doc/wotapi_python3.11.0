# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/top_vehicle_statistics_model.py
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class TopVehicleStatisticsModel(VehicleModel):
    __slots__ = ()

    def __init__(self, properties=17, commands=0):
        super(TopVehicleStatisticsModel, self).__init__(properties=properties, commands=commands)
        return

    def getBattles(self):
        return self._getNumber(10)

    def setBattles(self, value):
        self._setNumber(10, value)
        return

    def getWinSeries(self):
        return self._getReal(11)

    def setWinSeries(self, value):
        self._setReal(11, value)
        return

    def getDamage(self):
        return self._getNumber(12)

    def setDamage(self, value):
        self._setNumber(12, value)
        return

    def getAssist(self):
        return self._getNumber(13)

    def setAssist(self, value):
        self._setNumber(13, value)
        return

    def getPrestigePoints(self):
        return self._getNumber(14)

    def setPrestigePoints(self, value):
        self._setNumber(14, value)
        return

    def getMaxFrags(self):
        return self._getReal(15)

    def setMaxFrags(self, value):
        self._setReal(15, value)
        return

    def getDestruction(self):
        return self._getReal(16)

    def setDestruction(self, value):
        self._setReal(16, value)
        return

    def _initialize(self):
        super(TopVehicleStatisticsModel, self)._initialize()
        self._addNumberProperty('battles', 0)
        self._addRealProperty('winSeries', 0.0)
        self._addNumberProperty('damage', 0)
        self._addNumberProperty('assist', 0)
        self._addNumberProperty('prestigePoints', 0)
        self._addRealProperty('maxFrags', 0.0)
        self._addRealProperty('destruction', 0.0)
        return
