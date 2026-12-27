# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/style3d_product_model.py
from comp7.gui.impl.gen.view_models.views.lobby.base_product_model import BaseProductModel
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class Style3dProductModel(BaseProductModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(Style3dProductModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicleInfo(self):
        return self._getViewModel(9)

    @staticmethod
    def getVehicleInfoType():
        return VehicleModel

    def getName(self):
        return self._getString(10)

    def setName(self, value):
        self._setString(10, value)
        return

    def getCanGoToCustomization(self):
        return self._getBool(11)

    def setCanGoToCustomization(self, value):
        self._setBool(11, value)
        return

    def _initialize(self):
        super(Style3dProductModel, self)._initialize()
        self._addViewModelProperty('vehicleInfo', VehicleModel())
        self._addStringProperty('name', '')
        self._addBoolProperty('canGoToCustomization', False)
        return
