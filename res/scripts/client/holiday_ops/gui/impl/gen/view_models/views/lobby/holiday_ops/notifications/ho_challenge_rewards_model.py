# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_challenge_rewards_model.py
from enum import Enum
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.receiving_rewards_model import ReceivingRewardsModel

class Type(Enum):
    CHALLENGE = 'challenge'
    QUEST = 'quest'


class HoChallengeRewardsModel(ReceivingRewardsModel):
    __slots__ = ()

    def __init__(self, properties=11, commands=1):
        super(HoChallengeRewardsModel, self).__init__(properties=properties, commands=commands)
        return

    def getCompletedQuestsQuantity(self):
        return self._getNumber(6)

    def setCompletedQuestsQuantity(self, value):
        self._setNumber(6, value)
        return

    def getTotalQuestsQuantity(self):
        return self._getNumber(7)

    def setTotalQuestsQuantity(self, value):
        self._setNumber(7, value)
        return

    def getQuestsQuantity(self):
        return self._getNumber(8)

    def setQuestsQuantity(self, value):
        self._setNumber(8, value)
        return

    def getType(self):
        return Type(self._getString(9))

    def setType(self, value):
        self._setString(9, value.value)
        return

    def getCelebrity(self):
        return self._getString(10)

    def setCelebrity(self, value):
        self._setString(10, value)
        return

    def _initialize(self):
        super(HoChallengeRewardsModel, self)._initialize()
        self._addNumberProperty('completedQuestsQuantity', 0)
        self._addNumberProperty('totalQuestsQuantity', 0)
        self._addNumberProperty('questsQuantity', 0)
        self._addStringProperty('type', Type.CHALLENGE.value)
        self._addStringProperty('celebrity', '')
        return
