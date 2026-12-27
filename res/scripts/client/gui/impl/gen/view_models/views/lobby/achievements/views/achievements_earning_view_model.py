# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model import AdvancedAchievementModel

class AchievementsEarningViewModel(ViewModel):
    __slots__ = ('onShown', 'onGoToAchievement')

    def __init__(self, properties=2, commands=2):
        super(AchievementsEarningViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsAnimationPlaying(self):
        return self._getBool(0)

    def setIsAnimationPlaying(self, value):
        self._setBool(0, value)
        return

    def getAchievements(self):
        return self._getArray(1)

    def setAchievements(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getAchievementsType():
        return AdvancedAchievementModel

    def _initialize(self):
        super(AchievementsEarningViewModel, self)._initialize()
        self._addBoolProperty('isAnimationPlaying', False)
        self._addArrayProperty('achievements', Array())
        self.onShown = self._addCommand('onShown')
        self.onGoToAchievement = self._addCommand('onGoToAchievement')
        return
