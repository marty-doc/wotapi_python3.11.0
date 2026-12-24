# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/notifications_center_model.py
from frameworks.wulf import ViewModel

class NotificationsCenterModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(NotificationsCenterModel, self).__init__(properties=properties, commands=commands)
        return

    def getNewNotificationsCount(self):
        return self._getNumber(0)

    def setNewNotificationsCount(self, value):
        self._setNumber(0, value)
        return

    def getHasImportantNotification(self):
        return self._getBool(1)

    def setHasImportantNotification(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(NotificationsCenterModel, self)._initialize()
        self._addNumberProperty('newNotificationsCount', 0)
        self._addBoolProperty('hasImportantNotification', False)
        return
