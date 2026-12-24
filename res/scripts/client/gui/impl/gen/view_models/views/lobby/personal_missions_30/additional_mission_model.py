# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/additional_mission_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class AdditionalMissionType(Enum):
    DAILY = 'daily'
    WEEKLY = 'weekly'


class AdditionalMissionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(AdditionalMissionModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return AdditionalMissionType(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def getMaxPoints(self):
        return self._getNumber(1)

    def setMaxPoints(self, value):
        self._setNumber(1, value)
        return

    def getCurrentPoints(self):
        return self._getNumber(2)

    def setCurrentPoints(self, value):
        self._setNumber(2, value)
        return

    def getIsEnabled(self):
        return self._getBool(3)

    def setIsEnabled(self, value):
        self._setBool(3, value)
        return

    def getIsProgressHidden(self):
        return self._getBool(4)

    def setIsProgressHidden(self, value):
        self._setBool(4, value)
        return

    def _initialize(self):
        super(AdditionalMissionModel, self)._initialize()
        self._addStringProperty('type')
        self._addNumberProperty('maxPoints', 0)
        self._addNumberProperty('currentPoints', 0)
        self._addBoolProperty('isEnabled', False)
        self._addBoolProperty('isProgressHidden', False)
        return
