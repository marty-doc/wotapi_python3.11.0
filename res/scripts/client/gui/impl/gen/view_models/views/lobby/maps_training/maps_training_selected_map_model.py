# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_selected_map_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen import R
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel
from gui.impl.gen.view_models.views.lobby.maps_training.maps_training_minimap_point import MapsTrainingMinimapPoint
from gui.impl.gen.view_models.views.lobby.maps_training.maps_training_scenario_model import MapsTrainingScenarioModel

class MapsTrainingSelectedMapModel(ViewModel):
    __slots__ = ()
    MINIMAP_SIZE_DEFAULT = 570
    MINIMAP_SIZE_SMALL = 332

    def __init__(self, properties=10, commands=0):
        super(MapsTrainingSelectedMapModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(0)

    def setId(self, value):
        self._setString(0, value)
        return

    def getImage(self):
        return self._getResource(1)

    def setImage(self, value):
        self._setResource(1, value)
        return

    def getScenarioImage(self):
        return self._getResource(2)

    def setScenarioImage(self, value):
        self._setResource(2, value)
        return

    def getSelectedScenario(self):
        return self._getNumber(3)

    def setSelectedScenario(self, value):
        self._setNumber(3, value)
        return

    def getVehicleName(self):
        return self._getString(4)

    def setVehicleName(self, value):
        self._setString(4, value)
        return

    def getGroupId(self):
        return self._getNumber(5)

    def setGroupId(self, value):
        self._setNumber(5, value)
        return

    def getIsShowCompleteAnimation(self):
        return self._getBool(6)

    def setIsShowCompleteAnimation(self, value):
        self._setBool(6, value)
        return

    def getPoints(self):
        return self._getArray(7)

    def setPoints(self, value):
        self._setArray(7, value)
        return

    @staticmethod
    def getPointsType():
        return MapsTrainingMinimapPoint

    def getScenarios(self):
        return self._getArray(8)

    def setScenarios(self, value):
        self._setArray(8, value)
        return

    @staticmethod
    def getScenariosType():
        return MapsTrainingScenarioModel

    def getRewards(self):
        return self._getArray(9)

    def setRewards(self, value):
        self._setArray(9, value)
        return

    @staticmethod
    def getRewardsType():
        return BonusModel

    def _initialize(self):
        super(MapsTrainingSelectedMapModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addResourceProperty('image', R.invalid())
        self._addResourceProperty('scenarioImage', R.invalid())
        self._addNumberProperty('selectedScenario', 0)
        self._addStringProperty('vehicleName', '')
        self._addNumberProperty('groupId', 0)
        self._addBoolProperty('isShowCompleteAnimation', False)
        self._addArrayProperty('points', Array())
        self._addArrayProperty('scenarios', Array())
        self._addArrayProperty('rewards', Array())
        return
