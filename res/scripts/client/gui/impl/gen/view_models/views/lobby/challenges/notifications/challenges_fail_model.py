# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_fail_model.py
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class ChallengesFailModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=2, commands=1):
        super(ChallengesFailModel, self).__init__(properties=properties, commands=commands)
        return

    def getChallengeName(self):
        return self._getString(1)

    def setChallengeName(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(ChallengesFailModel, self)._initialize()
        self._addStringProperty('challengeName', '')
        self.onClick = self._addCommand('onClick')
        return
