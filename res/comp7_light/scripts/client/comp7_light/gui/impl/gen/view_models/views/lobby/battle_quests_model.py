# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_quests_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.missions.quest_model import QuestModel

class BattleQuestsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BattleQuestsModel, self).__init__(properties=properties, commands=commands)
        return

    def getTasksBattle(self):
        return self._getArray(0)

    def setTasksBattle(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getTasksBattleType():
        return QuestModel

    def getCurrentTimerDate(self):
        return self._getNumber(1)

    def setCurrentTimerDate(self, value):
        self._setNumber(1, value)
        return

    def getMissionsCompletedVisited(self):
        return self._getArray(2)

    def setMissionsCompletedVisited(self, value):
        self._setArray(2, value)
        return

    def _initialize(self):
        super(BattleQuestsModel, self)._initialize()
        self._addArrayProperty('tasksBattle', Array())
        self._addNumberProperty('currentTimerDate', 0)
        self._addArrayProperty('missionsCompletedVisited', Array())
        return
