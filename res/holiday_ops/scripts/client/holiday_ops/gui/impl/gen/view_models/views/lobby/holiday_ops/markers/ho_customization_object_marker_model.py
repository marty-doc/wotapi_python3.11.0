# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class MarkerType(Enum):
    FRIEND = 'friend'
    DEFAULT = 'default'


class HoCustomizationObjectMarkerModel(ViewModel):
    __slots__ = ('onLevelUpdate', )
    MAX_LEVEL = 5

    def __init__(self, properties=7, commands=1):
        super(HoCustomizationObjectMarkerModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrentLevel(self):
        return self._getNumber(0)

    def setCurrentLevel(self, value):
        self._setNumber(0, value)
        return

    def getObjectType(self):
        return self._getString(1)

    def setObjectType(self, value):
        self._setString(1, value)
        return

    def getMarkerType(self):
        return MarkerType(self._getString(2))

    def setMarkerType(self, value):
        self._setString(2, value.value)
        return

    def getIsAbleForUpgrade(self):
        return self._getBool(3)

    def setIsAbleForUpgrade(self, value):
        self._setBool(3, value)
        return

    def getIsCameraOnUnderSpace(self):
        return self._getBool(4)

    def setIsCameraOnUnderSpace(self, value):
        self._setBool(4, value)
        return

    def getIsVisible(self):
        return self._getBool(5)

    def setIsVisible(self, value):
        self._setBool(5, value)
        return

    def getIsMaxLevelState(self):
        return self._getBool(6)

    def setIsMaxLevelState(self, value):
        self._setBool(6, value)
        return

    def _initialize(self):
        super(HoCustomizationObjectMarkerModel, self)._initialize()
        self._addNumberProperty('currentLevel', 0)
        self._addStringProperty('objectType', '')
        self._addStringProperty('markerType')
        self._addBoolProperty('isAbleForUpgrade', False)
        self._addBoolProperty('isCameraOnUnderSpace', False)
        self._addBoolProperty('isVisible', True)
        self._addBoolProperty('isMaxLevelState', False)
        self.onLevelUpdate = self._addCommand('onLevelUpdate')
        return
