# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/weekly_quests_progress_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_results.progression.weekly_quest_progress_model import WeeklyQuestProgressModel

class WeeklyQuestsProgressModel(ViewModel):
    __slots__ = ('onNavigate', )
    PATH = 'coui://gui/gameface/_dist/production/mono/plugins/post_battle/weekly_quests/weekly_quests.js'

    def __init__(self, properties=1, commands=1):
        super(WeeklyQuestsProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getWeeklyQuests(self):
        return self._getArray(0)

    def setWeeklyQuests(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getWeeklyQuestsType():
        return WeeklyQuestProgressModel

    def _initialize(self):
        super(WeeklyQuestsProgressModel, self)._initialize()
        self._addArrayProperty('weeklyQuests', Array())
        self.onNavigate = self._addCommand('onNavigate')
        return
