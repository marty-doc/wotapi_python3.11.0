# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/gift_machine/ho_gift_machine_loot_list_view_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.gift_machine.reward_group_model import RewardGroupModel

class HoGiftMachineLootListViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoGiftMachineLootListViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getRewardGroups(self):
        return self._getArray(0)

    def setRewardGroups(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getRewardGroupsType():
        return RewardGroupModel

    def _initialize(self):
        super(HoGiftMachineLootListViewModel, self)._initialize()
        self._addArrayProperty('rewardGroups', Array())
        return
