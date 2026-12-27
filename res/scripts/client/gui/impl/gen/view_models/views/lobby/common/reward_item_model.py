# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.py
from gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model import ItemBonusModel

class RewardItemModel(ItemBonusModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(RewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getIcon(self):
        return self._getString(10)

    def setIcon(self, value):
        self._setString(10, value)
        return

    def getType(self):
        return self._getString(11)

    def setType(self, value):
        self._setString(11, value)
        return

    def _initialize(self):
        super(RewardItemModel, self)._initialize()
        self._addStringProperty('icon', '')
        self._addStringProperty('type', '')
        return
