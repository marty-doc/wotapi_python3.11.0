# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_owner_mission_completed_model.py
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class HoSackOwnerMissionCompletedModel(NotificationBaseModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(HoSackOwnerMissionCompletedModel, self).__init__(properties=properties, commands=commands)
        return

    def getMissionsCompleted(self):
        return self._getNumber(1)

    def setMissionsCompleted(self, value):
        self._setNumber(1, value)
        return

    def getMissionsTotal(self):
        return self._getNumber(2)

    def setMissionsTotal(self, value):
        self._setNumber(2, value)
        return

    def getBundleLevel(self):
        return self._getNumber(3)

    def setBundleLevel(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(HoSackOwnerMissionCompletedModel, self)._initialize()
        self._addNumberProperty('missionsCompleted', 0)
        self._addNumberProperty('missionsTotal', 0)
        self._addNumberProperty('bundleLevel', 0)
        return
