# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/retrain_premium_vehicle_dialog_model.py
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel
from gui.impl.gen.view_models.views.dialogs.dialog_template_view_model import DialogTemplateViewModel

class RetrainPremiumVehicleDialogModel(DialogTemplateViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=2):
        super(RetrainPremiumVehicleDialogModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicle(self):
        return self._getViewModel(6)

    @staticmethod
    def getVehicleType():
        return VehicleInfoModel

    def getIsMassRetrain(self):
        return self._getBool(7)

    def setIsMassRetrain(self, value):
        self._setBool(7, value)
        return

    def _initialize(self):
        super(RetrainPremiumVehicleDialogModel, self)._initialize()
        self._addViewModelProperty('vehicle', VehicleInfoModel())
        self._addBoolProperty('isMassRetrain', False)
        return
