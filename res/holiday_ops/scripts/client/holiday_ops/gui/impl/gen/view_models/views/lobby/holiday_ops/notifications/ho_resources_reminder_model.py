# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py
from enum import Enum
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class reminderType(Enum):
    PERSONAL = 'Personal'
    FRIENDS = 'Friends'
    FINDFRIENDS = 'FindFriends'


class HoResourcesReminderModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=6, commands=1):
        super(HoResourcesReminderModel, self).__init__(properties=properties, commands=commands)
        return

    def getResourcesCount(self):
        return self._getNumber(1)

    def setResourcesCount(self, value):
        self._setNumber(1, value)
        return

    def getIsExtra(self):
        return self._getBool(2)

    def setIsExtra(self, value):
        self._setBool(2, value)
        return

    def getViewType(self):
        return reminderType(self._getString(3))

    def setViewType(self, value):
        self._setString(3, value.value)
        return

    def getFriendName(self):
        return self._getString(4)

    def setFriendName(self, value):
        self._setString(4, value)
        return

    def getIsButtonDisabled(self):
        return self._getBool(5)

    def setIsButtonDisabled(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(HoResourcesReminderModel, self)._initialize()
        self._addNumberProperty('resourcesCount', 0)
        self._addBoolProperty('isExtra', False)
        self._addStringProperty('viewType')
        self._addStringProperty('friendName', '')
        self._addBoolProperty('isButtonDisabled', False)
        self.onClick = self._addCommand('onClick')
        return
