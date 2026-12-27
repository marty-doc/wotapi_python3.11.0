# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class RewardsSlotTooltipModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=13, commands=0):
        super(RewardsSlotTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getTitle(self):
        return self._getString(9)

    def setTitle(self, value):
        self._setString(9, value)
        return

    def getSubtitle(self):
        return self._getString(10)

    def setSubtitle(self, value):
        self._setString(10, value)
        return

    def getDescription(self):
        return self._getString(11)

    def setDescription(self, value):
        self._setString(11, value)
        return

    def getRarity(self):
        return self._getString(12)

    def setRarity(self, value):
        self._setString(12, value)
        return

    def _initialize(self):
        super(RewardsSlotTooltipModel, self)._initialize()
        self._addStringProperty('title', '')
        self._addStringProperty('subtitle', '')
        self._addStringProperty('description', '')
        self._addStringProperty('rarity', '')
        return
