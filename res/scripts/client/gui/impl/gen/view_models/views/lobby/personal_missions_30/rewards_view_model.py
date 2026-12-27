# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/rewards_view_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel
from gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model import StyleBonusModel

class RewardsViewType(Enum):
    VEHICLE_PART = 'vehiclePart'
    OPERATION_WITH_HONORS = 'operationWithHonors'
    CAMPAIGN_WITH_HONORS = 'campaignWithHonors'
    OPERATION = 'operation'


class RewardsViewModel(ViewModel):
    __slots__ = ('close', 'goToOperation', 'goToVehicle', 'disableVideoOverlaySound')
    ARG_REWARD_INDEX = 'tooltipId'

    def __init__(self, properties=10, commands=4):
        super(RewardsViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicle(self):
        return self._getViewModel(0)

    @staticmethod
    def getVehicleType():
        return VehicleInfoModel

    def getType(self):
        return RewardsViewType(self._getString(1))

    def setType(self, value):
        self._setString(1, value.value)
        return

    def getRewards(self):
        return self._getArray(2)

    def setRewards(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getRewardsType():
        return StyleBonusModel

    def getVehicleDetailName(self):
        return self._getString(3)

    def setVehicleDetailName(self, value):
        self._setString(3, value)
        return

    def getCampaignName(self):
        return self._getString(4)

    def setCampaignName(self, value):
        self._setString(4, value)
        return

    def getOperationName(self):
        return self._getString(5)

    def setOperationName(self, value):
        self._setString(5, value)
        return

    def getNextOperationName(self):
        return self._getString(6)

    def setNextOperationName(self, value):
        self._setString(6, value)
        return

    def getOperationId(self):
        return self._getNumber(7)

    def setOperationId(self, value):
        self._setNumber(7, value)
        return

    def getButtonDisabled(self):
        return self._getBool(8)

    def setButtonDisabled(self, value):
        self._setBool(8, value)
        return

    def getButtonVisible(self):
        return self._getBool(9)

    def setButtonVisible(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(RewardsViewModel, self)._initialize()
        self._addViewModelProperty('vehicle', VehicleInfoModel())
        self._addStringProperty('type')
        self._addArrayProperty('rewards', Array())
        self._addStringProperty('vehicleDetailName', '')
        self._addStringProperty('campaignName', '')
        self._addStringProperty('operationName', '')
        self._addStringProperty('nextOperationName', '')
        self._addNumberProperty('operationId', 0)
        self._addBoolProperty('buttonDisabled', False)
        self._addBoolProperty('buttonVisible', False)
        self.close = self._addCommand('close')
        self.goToOperation = self._addCommand('goToOperation')
        self.goToVehicle = self._addCommand('goToVehicle')
        self.disableVideoOverlaySound = self._addCommand('disableVideoOverlaySound')
        return
