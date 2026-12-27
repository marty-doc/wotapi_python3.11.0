# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.challenge_missions.challenge_quest_model import ChallengeQuestModel

class ChallengesPack(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ChallengesPack, self).__init__(properties=properties, commands=commands)
        return

    def getComplexity(self):
        return self._getString(0)

    def setComplexity(self, value):
        self._setString(0, value)
        return

    def getChallenges(self):
        return self._getArray(1)

    def setChallenges(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getChallengesType():
        return ChallengeQuestModel

    def _initialize(self):
        super(ChallengesPack, self)._initialize()
        self._addStringProperty('complexity', '')
        self._addArrayProperty('challenges', Array())
        return
