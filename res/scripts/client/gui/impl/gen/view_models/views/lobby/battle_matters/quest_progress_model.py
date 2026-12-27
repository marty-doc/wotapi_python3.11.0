# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/quest_progress_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.battle_matters.intermediate_quest_model import IntermediateQuestModel

class QuestProgressModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(QuestProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getCountCompleted(self):
        return self._getNumber(0)

    def setCountCompleted(self, value):
        self._setNumber(0, value)
        return

    def getTotalQuests(self):
        return self._getNumber(1)

    def setTotalQuests(self, value):
        self._setNumber(1, value)
        return

    def getLastSeenProgress(self):
        return self._getNumber(2)

    def setLastSeenProgress(self, value):
        self._setNumber(2, value)
        return

    def getMainRewardReceived(self):
        return self._getBool(3)

    def setMainRewardReceived(self, value):
        self._setBool(3, value)
        return

    def getIntermediateQuests(self):
        return self._getArray(4)

    def setIntermediateQuests(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getIntermediateQuestsType():
        return IntermediateQuestModel

    def _initialize(self):
        super(QuestProgressModel, self)._initialize()
        self._addNumberProperty('countCompleted', 0)
        self._addNumberProperty('totalQuests', 0)
        self._addNumberProperty('lastSeenProgress', 0)
        self._addBoolProperty('mainRewardReceived', False)
        self._addArrayProperty('intermediateQuests', Array())
        return
