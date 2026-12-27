# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/reward_available_notification_view_model.py
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class RewardAvailableNotificationViewModel(NotificationBaseModel):
    __slots__ = ('onClose', 'onClaimReward')

    def __init__(self, properties=3, commands=2):
        super(RewardAvailableNotificationViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getTimeLeft(self):
        return self._getNumber(1)

    def setTimeLeft(self, value):
        self._setNumber(1, value)
        return

    def getIsDisabled(self):
        return self._getBool(2)

    def setIsDisabled(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(RewardAvailableNotificationViewModel, self)._initialize()
        self._addNumberProperty('timeLeft', 0)
        self._addBoolProperty('isDisabled', False)
        self.onClose = self._addCommand('onClose')
        self.onClaimReward = self._addCommand('onClaimReward')
        return
