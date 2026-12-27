# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_result_model.py
from enum import IntEnum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen import R
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel

class DoneValueEnum(IntEnum):
    UNDONE = 0
    PARTIALDONE = 1
    DONE = 2


class MapsTrainingResultModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=13, commands=1):
        super(MapsTrainingResultModel, self).__init__(properties=properties, commands=commands)
        return

    def getDoneValue(self):
        return DoneValueEnum(self._getNumber(0))

    def setDoneValue(self, value):
        self._setNumber(0, value.value)
        return

    def getMapID(self):
        return self._getString(1)

    def setMapID(self, value):
        self._setString(1, value)
        return

    def getMapName(self):
        return self._getResource(2)

    def setMapName(self, value):
        self._setResource(2, value)
        return

    def getModeId(self):
        return self._getString(3)

    def setModeId(self, value):
        self._setString(3, value)
        return

    def getSelectedScenario(self):
        return self._getString(4)

    def setSelectedScenario(self, value):
        self._setString(4, value)
        return

    def getSelectedVehicleType(self):
        return self._getResource(5)

    def setSelectedVehicleType(self, value):
        self._setResource(5, value)
        return

    def getKills(self):
        return self._getNumber(6)

    def setKills(self, value):
        self._setNumber(6, value)
        return

    def getAllTargets(self):
        return self._getNumber(7)

    def setAllTargets(self, value):
        self._setNumber(7, value)
        return

    def getTime(self):
        return self._getString(8)

    def setTime(self, value):
        self._setString(8, value)
        return

    def getVehicleImage(self):
        return self._getResource(9)

    def setVehicleImage(self, value):
        self._setResource(9, value)
        return

    def getWasDone(self):
        return self._getBool(10)

    def setWasDone(self, value):
        self._setBool(10, value)
        return

    def getHangarReady(self):
        return self._getBool(11)

    def setHangarReady(self, value):
        self._setBool(11, value)
        return

    def getRewards(self):
        return self._getArray(12)

    def setRewards(self, value):
        self._setArray(12, value)
        return

    @staticmethod
    def getRewardsType():
        return BonusModel

    def _initialize(self):
        super(MapsTrainingResultModel, self)._initialize()
        self._addNumberProperty('doneValue')
        self._addStringProperty('mapID', '')
        self._addResourceProperty('mapName', R.invalid())
        self._addStringProperty('modeId', '')
        self._addStringProperty('selectedScenario', '')
        self._addResourceProperty('selectedVehicleType', R.invalid())
        self._addNumberProperty('kills', 0)
        self._addNumberProperty('allTargets', 0)
        self._addStringProperty('time', '')
        self._addResourceProperty('vehicleImage', R.invalid())
        self._addBoolProperty('wasDone', False)
        self._addBoolProperty('hangarReady', False)
        self._addArrayProperty('rewards', Array())
        self.onClose = self._addCommand('onClose')
        return
