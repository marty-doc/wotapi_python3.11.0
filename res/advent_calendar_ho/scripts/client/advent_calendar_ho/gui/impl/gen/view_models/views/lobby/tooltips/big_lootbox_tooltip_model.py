# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from advent_calendar_ho.gui.impl.gen.view_models.views.lobby.tooltips.lootbox_group_model import LootboxGroupModel

class ProgressionState(Enum):
    REWARD_RECEIVED = 'rewardReceived'
    REWARD_IN_PROGRESS = 'rewardInProgress'
    REWARD_LOCKED = 'rewardLocked'


class BigLootboxTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(BigLootboxTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return ProgressionState(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getDoorsToOpenAmount(self):
        return self._getNumber(1)

    def setDoorsToOpenAmount(self, value):
        self._setNumber(1, value)
        return

    def getIsPostEvent(self):
        return self._getBool(2)

    def setIsPostEvent(self, value):
        self._setBool(2, value)
        return

    def getBoxName(self):
        return self._getString(3)

    def setBoxName(self, value):
        self._setString(3, value)
        return

    def getBoxCategory(self):
        return self._getString(4)

    def setBoxCategory(self, value):
        self._setString(4, value)
        return

    def getIsShowStatus(self):
        return self._getBool(5)

    def setIsShowStatus(self, value):
        self._setBool(5, value)
        return

    def getGroups(self):
        return self._getArray(6)

    def setGroups(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getGroupsType():
        return LootboxGroupModel

    def _initialize(self):
        super(BigLootboxTooltipModel, self)._initialize()
        self._addStringProperty('state')
        self._addNumberProperty('doorsToOpenAmount', 0)
        self._addBoolProperty('isPostEvent', False)
        self._addStringProperty('boxName', '')
        self._addStringProperty('boxCategory', '')
        self._addBoolProperty('isShowStatus', False)
        self._addArrayProperty('groups', Array())
        return
