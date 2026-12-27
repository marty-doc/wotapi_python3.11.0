# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class PerkAvailableViewModel(NotificationBaseModel):
    __slots__ = ('onClose', 'onGoToProgression')

    def __init__(self, properties=3, commands=2):
        super(PerkAvailableViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicle(self):
        return self._getViewModel(1)

    @staticmethod
    def getVehicleType():
        return VehicleModel

    def getIsDisabled(self):
        return self._getBool(2)

    def setIsDisabled(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(PerkAvailableViewModel, self)._initialize()
        self._addViewModelProperty('vehicle', VehicleModel())
        self._addBoolProperty('isDisabled', False)
        self.onClose = self._addCommand('onClose')
        self.onGoToProgression = self._addCommand('onGoToProgression')
        return
