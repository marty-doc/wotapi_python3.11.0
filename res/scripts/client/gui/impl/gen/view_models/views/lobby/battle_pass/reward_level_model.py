# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_level_model.py
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel
from gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model import RewardItemModel

class RewardLevelModel(ViewModel):
    __slots__ = ()
    DISABLED = 0
    NOT_REACHED = 1
    REACHED = 2
    NOT_CHOSEN = 3

    def __init__(self, properties=10, commands=0):
        super(RewardLevelModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def freeRewardItems(self):
        return self._getViewModel(0)

    @staticmethod
    def getFreeRewardItemsType():
        return RewardItemModel

    @property
    def paidRewardItems(self):
        return self._getViewModel(1)

    @staticmethod
    def getPaidRewardItemsType():
        return RewardItemModel

    def getLevel(self):
        return self._getNumber(2)

    def setLevel(self, value):
        self._setNumber(2, value)
        return

    def getLevelPoints(self):
        return self._getNumber(3)

    def setLevelPoints(self, value):
        self._setNumber(3, value)
        return

    def getIsRare(self):
        return self._getBool(4)

    def setIsRare(self, value):
        self._setBool(4, value)
        return

    def getState(self):
        return self._getNumber(5)

    def setState(self, value):
        self._setNumber(5, value)
        return

    def getNeedTakeFree(self):
        return self._getBool(6)

    def setNeedTakeFree(self, value):
        self._setBool(6, value)
        return

    def getIsFreeRewardChoiceEnabled(self):
        return self._getBool(7)

    def setIsFreeRewardChoiceEnabled(self, value):
        self._setBool(7, value)
        return

    def getNeedTakePaid(self):
        return self._getBool(8)

    def setNeedTakePaid(self, value):
        self._setBool(8, value)
        return

    def getIsPaidRewardChoiceEnabled(self):
        return self._getBool(9)

    def setIsPaidRewardChoiceEnabled(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(RewardLevelModel, self)._initialize()
        self._addViewModelProperty('freeRewardItems', UserListModel())
        self._addViewModelProperty('paidRewardItems', UserListModel())
        self._addNumberProperty('level', 0)
        self._addNumberProperty('levelPoints', 0)
        self._addBoolProperty('isRare', False)
        self._addNumberProperty('state', -1)
        self._addBoolProperty('needTakeFree', False)
        self._addBoolProperty('isFreeRewardChoiceEnabled', False)
        self._addBoolProperty('needTakePaid', False)
        self._addBoolProperty('isPaidRewardChoiceEnabled', False)
        return
