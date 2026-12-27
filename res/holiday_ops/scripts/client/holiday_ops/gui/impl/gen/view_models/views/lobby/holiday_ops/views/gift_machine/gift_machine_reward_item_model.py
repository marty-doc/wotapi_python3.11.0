# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/gift_machine/gift_machine_reward_item_model.py
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model import RewardItemModel

class GiftMachineRewardItemModel(RewardItemModel):
    __slots__ = ()

    def __init__(self, properties=19, commands=0):
        super(GiftMachineRewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicleInfo(self):
        return self._getViewModel(16)

    @staticmethod
    def getVehicleInfoType():
        return VehicleInfoModel

    def getRentDays(self):
        return self._getNumber(17)

    def setRentDays(self, value):
        self._setNumber(17, value)
        return

    def getRentBattles(self):
        return self._getNumber(18)

    def setRentBattles(self, value):
        self._setNumber(18, value)
        return

    def _initialize(self):
        super(GiftMachineRewardItemModel, self)._initialize()
        self._addViewModelProperty('vehicleInfo', VehicleInfoModel())
        self._addNumberProperty('rentDays', 0)
        self._addNumberProperty('rentBattles', 0)
        return
