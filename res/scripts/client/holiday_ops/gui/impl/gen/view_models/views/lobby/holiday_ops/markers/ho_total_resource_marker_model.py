# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_total_resource_marker_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class MarkerType(Enum):
    FRIEND = 'friend'
    DEFAULT = 'default'


class HoTotalResourceMarkerModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(HoTotalResourceMarkerModel, self).__init__(properties=properties, commands=commands)
        return

    def getAmount(self):
        return self._getNumber(0)

    def setAmount(self, value):
        self._setNumber(0, value)
        return

    def getMarkerType(self):
        return MarkerType(self._getString(1))

    def setMarkerType(self, value):
        self._setString(1, value.value)
        return

    def getIsVisible(self):
        return self._getBool(2)

    def setIsVisible(self, value):
        self._setBool(2, value)
        return

    def getIsDisabled(self):
        return self._getBool(3)

    def setIsDisabled(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(HoTotalResourceMarkerModel, self)._initialize()
        self._addNumberProperty('amount', 0)
        self._addStringProperty('markerType')
        self._addBoolProperty('isVisible', True)
        self._addBoolProperty('isDisabled', False)
        return
