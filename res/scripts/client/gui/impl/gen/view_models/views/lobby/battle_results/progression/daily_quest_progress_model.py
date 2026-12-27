# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/daily_quest_progress_model.py
from enum import Enum
from gui.impl.gen.view_models.common.missions.daily_quest_model import DailyQuestModel

class DailyQuestTypes(Enum):
    EASY = 'easy'
    MEDIUM = 'medium'
    HARD = 'hard'
    BONUS = 'bonus'
    PREMIUM = 'premium'
    EPIC = 'epic'


class DailyQuestProgressModel(DailyQuestModel):
    __slots__ = ()

    def __init__(self, properties=14, commands=0):
        super(DailyQuestProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getLevel(self):
        return DailyQuestTypes(self._getString(12))

    def setLevel(self, value):
        self._setString(12, value.value)
        return

    def getNavigationEnabled(self):
        return self._getBool(13)

    def setNavigationEnabled(self, value):
        self._setBool(13, value)
        return

    def _initialize(self):
        super(DailyQuestProgressModel, self)._initialize()
        self._addStringProperty('level')
        self._addBoolProperty('navigationEnabled', False)
        return
