# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/vehicle_model.py
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel

class VehicleModel(VehicleInfoModel):
    __slots__ = ()

    def __init__(self, properties=19, commands=0):
        super(VehicleModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehicleCD(self):
        return self._getNumber(17)

    def setVehicleCD(self, value):
        self._setNumber(17, value)
        return

    def getVehicleIconName(self):
        return self._getString(18)

    def setVehicleIconName(self, value):
        self._setString(18, value)
        return

    def _initialize(self):
        super(VehicleModel, self)._initialize()
        self._addNumberProperty('vehicleCD', 0)
        self._addStringProperty('vehicleIconName', '')
        return
