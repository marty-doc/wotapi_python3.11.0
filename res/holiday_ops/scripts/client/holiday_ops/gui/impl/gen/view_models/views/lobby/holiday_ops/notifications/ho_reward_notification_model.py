# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_reward_notification_model.py
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model import RewardItemModel

class HoRewardNotificationModel(RewardItemModel):
    __slots__ = ()

    def __init__(self, properties=21, commands=0):
        super(HoRewardNotificationModel, self).__init__(properties=properties, commands=commands)
        return

    def getIntCD(self):
        return self._getNumber(16)

    def setIntCD(self, value):
        self._setNumber(16, value)
        return

    def getVehicleLvl(self):
        return self._getString(17)

    def setVehicleLvl(self, value):
        self._setString(17, value)
        return

    def getVehicleName(self):
        return self._getString(18)

    def setVehicleName(self, value):
        self._setString(18, value)
        return

    def getLevel(self):
        return self._getNumber(19)

    def setLevel(self, value):
        self._setNumber(19, value)
        return

    def getSelectedVehicle(self):
        return self._getString(20)

    def setSelectedVehicle(self, value):
        self._setString(20, value)
        return

    def _initialize(self):
        super(HoRewardNotificationModel, self)._initialize()
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('vehicleLvl', '')
        self._addStringProperty('vehicleName', '')
        self._addNumberProperty('level', 0)
        self._addStringProperty('selectedVehicle', '')
        return
