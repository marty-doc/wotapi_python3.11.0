# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_challenge_completed_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel
from gui.impl.gen.view_models.views.lobby.challenges.bonus_model import BonusModel

class ChallengesChallengeCompletedModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=4, commands=1):
        super(ChallengesChallengeCompletedModel, self).__init__(properties=properties, commands=commands)
        return

    def getChallengeName(self):
        return self._getString(1)

    def setChallengeName(self, value):
        self._setString(1, value)
        return

    def getAnyMissionsLeft(self):
        return self._getBool(2)

    def setAnyMissionsLeft(self, value):
        self._setBool(2, value)
        return

    def getRewards(self):
        return self._getArray(3)

    def setRewards(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getRewardsType():
        return BonusModel

    def _initialize(self):
        super(ChallengesChallengeCompletedModel, self)._initialize()
        self._addStringProperty('challengeName', '')
        self._addBoolProperty('anyMissionsLeft', False)
        self._addArrayProperty('rewards', Array())
        self.onClick = self._addCommand('onClick')
        return
