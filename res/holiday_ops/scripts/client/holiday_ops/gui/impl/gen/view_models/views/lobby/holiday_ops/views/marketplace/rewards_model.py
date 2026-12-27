# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/rewards_model.py
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class RewardsModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(RewardsModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsReceived(self):
        return self._getBool(9)

    def setIsReceived(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(RewardsModel, self)._initialize()
        self._addBoolProperty('isReceived', False)
        return
