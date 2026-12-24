# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_param_group_view_model.py
from enum import IntEnum
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_base_view_model import VehicleParamBaseViewModel
from gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_indicator_view_model import VehicleParamIndicatorViewModel
from gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_view_model import VehicleParamViewModel

class BuffIconType(IntEnum):
    NONE = 0
    INCREASE = 1
    DECREASE = 2
    MIXED = 3


class VehicleParamGroupViewModel(VehicleParamBaseViewModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(VehicleParamGroupViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def indicator(self):
        return self._getViewModel(5)

    @staticmethod
    def getIndicatorType():
        return VehicleParamIndicatorViewModel

    def getIsOpen(self):
        return self._getBool(6)

    def setIsOpen(self, value):
        self._setBool(6, value)
        return

    def getIsSituational(self):
        return self._getBool(7)

    def setIsSituational(self, value):
        self._setBool(7, value)
        return

    def getBuffIconType(self):
        return BuffIconType(self._getNumber(8))

    def setBuffIconType(self, value):
        self._setNumber(8, value.value)
        return

    def getAdditionalValue(self):
        return self._getString(9)

    def setAdditionalValue(self, value):
        self._setString(9, value)
        return

    def getParams(self):
        return self._getArray(10)

    def setParams(self, value):
        self._setArray(10, value)
        return

    @staticmethod
    def getParamsType():
        return VehicleParamViewModel

    def getExtraParams(self):
        return self._getArray(11)

    def setExtraParams(self, value):
        self._setArray(11, value)
        return

    @staticmethod
    def getExtraParamsType():
        return VehicleParamViewModel

    def _initialize(self):
        super(VehicleParamGroupViewModel, self)._initialize()
        self._addViewModelProperty('indicator', VehicleParamIndicatorViewModel())
        self._addBoolProperty('isOpen', False)
        self._addBoolProperty('isSituational', False)
        self._addNumberProperty('buffIconType')
        self._addStringProperty('additionalValue', '')
        self._addArrayProperty('params', Array())
        self._addArrayProperty('extraParams', Array())
        return
