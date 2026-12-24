# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/sack_reward_model.py
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model import RewardItemModel

class SackRewardModel(RewardItemModel):
    __slots__ = ()

    def __init__(self, properties=17, commands=0):
        super(SackRewardModel, self).__init__(properties=properties, commands=commands)
        return

    def getItemType(self):
        return self._getString(16)

    def setItemType(self, value):
        self._setString(16, value)
        return

    def _initialize(self):
        super(SackRewardModel, self)._initialize()
        self._addStringProperty('itemType', 'style')
        return
