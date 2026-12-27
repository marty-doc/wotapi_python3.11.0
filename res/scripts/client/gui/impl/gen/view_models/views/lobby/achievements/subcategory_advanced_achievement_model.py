# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py
from gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model import AdvancedAchievementModel

class SubcategoryAdvancedAchievementModel(AdvancedAchievementModel):
    __slots__ = ()

    def __init__(self, properties=18, commands=0):
        super(SubcategoryAdvancedAchievementModel, self).__init__(properties=properties, commands=commands)
        return

    def getPrevValue(self):
        return self._getNumber(15)

    def setPrevValue(self, value):
        self._setNumber(15, value)
        return

    def getPrevAchievementScore(self):
        return self._getNumber(16)

    def setPrevAchievementScore(self, value):
        self._setNumber(16, value)
        return

    def getBubbles(self):
        return self._getNumber(17)

    def setBubbles(self, value):
        self._setNumber(17, value)
        return

    def _initialize(self):
        super(SubcategoryAdvancedAchievementModel, self)._initialize()
        self._addNumberProperty('prevValue', 0)
        self._addNumberProperty('prevAchievementScore', 0)
        self._addNumberProperty('bubbles', 0)
        return
