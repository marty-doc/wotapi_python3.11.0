# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class StartNotificationModel(NotificationBaseModel):
    __slots__ = ('onOpenBundle', )

    def __init__(self, properties=4, commands=1):
        super(StartNotificationModel, self).__init__(properties=properties, commands=commands)
        return

    def getBundleID(self):
        return self._getNumber(1)

    def setBundleID(self, value):
        self._setNumber(1, value)
        return

    def getBundleType(self):
        return self._getString(2)

    def setBundleType(self, value):
        self._setString(2, value)
        return

    def getIsButtonDisabled(self):
        return self._getBool(3)

    def setIsButtonDisabled(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(StartNotificationModel, self)._initialize()
        self._addNumberProperty('bundleID', 0)
        self._addStringProperty('bundleType', '')
        self._addBoolProperty('isButtonDisabled', False)
        self.onOpenBundle = self._addCommand('onOpenBundle')
        return
