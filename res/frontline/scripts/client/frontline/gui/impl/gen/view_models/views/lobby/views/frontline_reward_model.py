# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py
from enum import Enum
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class ClaimState(Enum):
    STATIC = 'static'
    CLAIMABLE = 'claimable'


class FrontlineRewardModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=13, commands=0):
        super(FrontlineRewardModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(9)

    def setId(self, value):
        self._setString(9, value)
        return

    def getClaimState(self):
        return ClaimState(self._getString(10))

    def setClaimState(self, value):
        self._setString(10, value.value)
        return

    def getType(self):
        return self._getString(11)

    def setType(self, value):
        self._setString(11, value)
        return

    def getOverlayType(self):
        return self._getString(12)

    def setOverlayType(self, value):
        self._setString(12, value)
        return

    def _initialize(self):
        super(FrontlineRewardModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addStringProperty('claimState')
        self._addStringProperty('type', '')
        self._addStringProperty('overlayType', '')
        return
