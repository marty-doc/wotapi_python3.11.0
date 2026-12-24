# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_quest_card_model.py
from enum import IntEnum
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.guest_reward_item_model import GuestRewardItemModel

class CardState(IntEnum):
    LOCKED = 0
    ACTIVE = 1
    COMPLETED = 2
    JUSTCOMPLETED = 3


class HoQuestCardModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(HoQuestCardModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(0)

    def setId(self, value):
        self._setString(0, value)
        return

    def getPrice(self):
        return self._getNumber(1)

    def setPrice(self, value):
        self._setNumber(1, value)
        return

    def getResource(self):
        return self._getString(2)

    def setResource(self, value):
        self._setString(2, value)
        return

    def getIsNotEnough(self):
        return self._getBool(3)

    def setIsNotEnough(self, value):
        self._setBool(3, value)
        return

    def getState(self):
        return CardState(self._getNumber(4))

    def setState(self, value):
        self._setNumber(4, value.value)
        return

    def getRewards(self):
        return self._getArray(5)

    def setRewards(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getRewardsType():
        return GuestRewardItemModel

    def getIsTriggerHintAnimationShown(self):
        return self._getBool(6)

    def setIsTriggerHintAnimationShown(self, value):
        self._setBool(6, value)
        return

    def _initialize(self):
        super(HoQuestCardModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addNumberProperty('price', 0)
        self._addStringProperty('resource', '')
        self._addBoolProperty('isNotEnough', False)
        self._addNumberProperty('state')
        self._addArrayProperty('rewards', Array())
        self._addBoolProperty('isTriggerHintAnimationShown', False)
        return
