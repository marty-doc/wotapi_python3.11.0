# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/operation_model.py
from gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums import OperationState
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.personal_missions_30.additional_mission_model import AdditionalMissionModel
from gui.impl.gen.view_models.views.lobby.personal_missions_30.detail_model import DetailModel
from gui.impl.gen.view_models.views.lobby.personal_missions_30.main_view_reward_model import MainViewRewardModel
from gui.impl.gen.view_models.views.lobby.personal_missions_30.mission_model import MissionModel

class OperationModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(OperationModel, self).__init__(properties=properties, commands=commands)
        return

    def getRewards(self):
        return self._getArray(0)

    def setRewards(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getRewardsType():
        return MainViewRewardModel

    def getDetails(self):
        return self._getArray(1)

    def setDetails(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getDetailsType():
        return DetailModel

    def getMissions(self):
        return self._getArray(2)

    def setMissions(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getMissionsType():
        return MissionModel

    def getAdditionalMissions(self):
        return self._getArray(3)

    def setAdditionalMissions(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getAdditionalMissionsType():
        return AdditionalMissionModel

    def getOperationId(self):
        return self._getNumber(4)

    def setOperationId(self, value):
        self._setNumber(4, value)
        return

    def getOperationState(self):
        return OperationState(self._getString(5))

    def setOperationState(self, value):
        self._setString(5, value.value)
        return

    def getValue(self):
        return self._getNumber(6)

    def setValue(self, value):
        self._setNumber(6, value)
        return

    def getMaxValue(self):
        return self._getNumber(7)

    def setMaxValue(self, value):
        self._setNumber(7, value)
        return

    def getDeltaFrom(self):
        return self._getNumber(8)

    def setDeltaFrom(self, value):
        self._setNumber(8, value)
        return

    def getVehicleInHangar(self):
        return self._getBool(9)

    def setVehicleInHangar(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(OperationModel, self)._initialize()
        self._addArrayProperty('rewards', Array())
        self._addArrayProperty('details', Array())
        self._addArrayProperty('missions', Array())
        self._addArrayProperty('additionalMissions', Array())
        self._addNumberProperty('operationId', 0)
        self._addStringProperty('operationState')
        self._addNumberProperty('value', 0)
        self._addNumberProperty('maxValue', 0)
        self._addNumberProperty('deltaFrom', 0)
        self._addBoolProperty('vehicleInHangar', False)
        return
