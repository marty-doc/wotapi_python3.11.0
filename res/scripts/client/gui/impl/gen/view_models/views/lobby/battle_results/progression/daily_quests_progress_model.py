# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/daily_quests_progress_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_results.progression.daily_quest_progress_model import DailyQuestProgressModel

class DailyQuestsProgressModel(ViewModel):
    __slots__ = ('onNavigate', )
    PATH = 'coui://gui/gameface/_dist/production/mono/plugins/post_battle/daily_quests/daily_quests.js'

    def __init__(self, properties=1, commands=1):
        super(DailyQuestsProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getDailyQuests(self):
        return self._getArray(0)

    def setDailyQuests(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getDailyQuestsType():
        return DailyQuestProgressModel

    def _initialize(self):
        super(DailyQuestsProgressModel, self)._initialize()
        self._addArrayProperty('dailyQuests', Array())
        self.onNavigate = self._addCommand('onNavigate')
        return
