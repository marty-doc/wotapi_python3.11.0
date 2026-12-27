# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/notifications/free_xp_vehicle_obtained_model.py
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class FreeXpVehicleObtainedModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=1, commands=1):
        super(FreeXpVehicleObtainedModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(FreeXpVehicleObtainedModel, self)._initialize()
        self.onClick = self._addCommand('onClick')
        return
