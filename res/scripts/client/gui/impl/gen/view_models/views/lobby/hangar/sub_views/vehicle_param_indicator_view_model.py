# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_param_indicator_view_model.py
from frameworks.wulf import ViewModel

class VehicleParamIndicatorViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(VehicleParamIndicatorViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsUseAnim(self):
        return self._getBool(0)

    def setIsUseAnim(self, value):
        self._setBool(0, value)
        return

    def getDelta(self):
        return self._getNumber(1)

    def setDelta(self, value):
        self._setNumber(1, value)
        return

    def getMarkerValue(self):
        return self._getNumber(2)

    def setMarkerValue(self, value):
        self._setNumber(2, value)
        return

    def getMaxValue(self):
        return self._getNumber(3)

    def setMaxValue(self, value):
        self._setNumber(3, value)
        return

    def getValue(self):
        return self._getNumber(4)

    def setValue(self, value):
        self._setNumber(4, value)
        return

    def getMinValue(self):
        return self._getNumber(5)

    def setMinValue(self, value):
        self._setNumber(5, value)
        return

    def getCurrentPercent(self):
        return self._getNumber(6)

    def setCurrentPercent(self, value):
        self._setNumber(6, value)
        return

    def getModifiedPercent(self):
        return self._getNumber(7)

    def setModifiedPercent(self, value):
        self._setNumber(7, value)
        return

    def _initialize(self):
        super(VehicleParamIndicatorViewModel, self)._initialize()
        self._addBoolProperty('isUseAnim', False)
        self._addNumberProperty('delta', 0)
        self._addNumberProperty('markerValue', 0)
        self._addNumberProperty('maxValue', 0)
        self._addNumberProperty('value', 0)
        self._addNumberProperty('minValue', 0)
        self._addNumberProperty('currentPercent', 0)
        self._addNumberProperty('modifiedPercent', 0)
        return
