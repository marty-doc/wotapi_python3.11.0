# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/holiday_final_view_model.py
from enum import Enum, IntEnum
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.battle_pass.awards_widget_model import AwardsWidgetModel
from gui.impl.gen.view_models.views.lobby.battle_pass.battle_pass_buy_rewards_view_model import BattlePassBuyRewardsViewModel

class ChapterStates(IntEnum):
    ACTIVE = 0
    PAUSED = 1
    COMPLETED = 2
    NOTSTARTED = 3


class FinalRewardTypes(Enum):
    VEHICLE = 'vehicle'
    STYLE = 'style'
    TANKMAN = 'tankman'


class HolidayFinalViewModel(ViewModel):
    __slots__ = ('onTakeRewardsClick', 'showTankmen', 'onPreviewVehicle', 'showHangar',
                 'onClose')
    BUY_STATE = 'buyState'
    REWARDS_STATE = 'rewardsState'
    TANKMEN_STATE = 'tankmenState'
    SELECTABLE_REWARDS_STATE = 'selectableRewardsState'
    FINAL_STATE = 'finalState'

    def __init__(self, properties=10, commands=5):
        super(HolidayFinalViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def rewards(self):
        return self._getViewModel(0)

    @staticmethod
    def getRewardsType():
        return BattlePassBuyRewardsViewModel

    @property
    def awardsWidget(self):
        return self._getViewModel(1)

    @staticmethod
    def getAwardsWidgetType():
        return AwardsWidgetModel

    def getState(self):
        return self._getString(2)

    def setState(self, value):
        self._setString(2, value)
        return

    def getNotChosenRewardCount(self):
        return self._getNumber(3)

    def setNotChosenRewardCount(self, value):
        self._setNumber(3, value)
        return

    def getIsChooseRewardsEnabled(self):
        return self._getBool(4)

    def setIsChooseRewardsEnabled(self, value):
        self._setBool(4, value)
        return

    def getChapterID(self):
        return self._getNumber(5)

    def setChapterID(self, value):
        self._setNumber(5, value)
        return

    def getCurrentLevel(self):
        return self._getNumber(6)

    def setCurrentLevel(self, value):
        self._setNumber(6, value)
        return

    def getChapterState(self):
        return ChapterStates(self._getNumber(7))

    def setChapterState(self, value):
        self._setNumber(7, value.value)
        return

    def getFinalRewardType(self):
        return FinalRewardTypes(self._getString(8))

    def setFinalRewardType(self, value):
        self._setString(8, value.value)
        return

    def getIsSeasonEndingSoon(self):
        return self._getBool(9)

    def setIsSeasonEndingSoon(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(HolidayFinalViewModel, self)._initialize()
        self._addViewModelProperty('rewards', BattlePassBuyRewardsViewModel())
        self._addViewModelProperty('awardsWidget', AwardsWidgetModel())
        self._addStringProperty('state', 'buyState')
        self._addNumberProperty('notChosenRewardCount', 0)
        self._addBoolProperty('isChooseRewardsEnabled', True)
        self._addNumberProperty('chapterID', 0)
        self._addNumberProperty('currentLevel', 0)
        self._addNumberProperty('chapterState')
        self._addStringProperty('finalRewardType')
        self._addBoolProperty('isSeasonEndingSoon', False)
        self.onTakeRewardsClick = self._addCommand('onTakeRewardsClick')
        self.showTankmen = self._addCommand('showTankmen')
        self.onPreviewVehicle = self._addCommand('onPreviewVehicle')
        self.showHangar = self._addCommand('showHangar')
        self.onClose = self._addCommand('onClose')
        return
