# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_rewards_renderer_model.py
from gui.impl.wrappers.user_list_model import UserListModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_with_roman_numbers_model import HoWithRomanNumbersModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.level_rewards_group_model import LevelRewardsGroupModel

class HoRewardsRendererModel(HoWithRomanNumbersModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(HoRewardsRendererModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def rewardsGroup(self):
        return self._getViewModel(1)

    @staticmethod
    def getRewardsGroupType():
        return LevelRewardsGroupModel

    def getIdx(self):
        return self._getNumber(2)

    def setIdx(self, value):
        self._setNumber(2, value)
        return

    def getLevelText(self):
        return self._getString(3)

    def setLevelText(self, value):
        self._setString(3, value)
        return

    def getIsLevelAchieved(self):
        return self._getBool(4)

    def setIsLevelAchieved(self, value):
        self._setBool(4, value)
        return

    def getIsCurrentLevel(self):
        return self._getBool(5)

    def setIsCurrentLevel(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(HoRewardsRendererModel, self)._initialize()
        self._addViewModelProperty('rewardsGroup', UserListModel())
        self._addNumberProperty('idx', 0)
        self._addStringProperty('levelText', '')
        self._addBoolProperty('isLevelAchieved', False)
        self._addBoolProperty('isCurrentLevel', False)
        return
