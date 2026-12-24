# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/difficulty_item_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class StateEnum(Enum):
    DEFAULT = 'default'
    SELECTED = 'selected'


class DifficultyItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(DifficultyItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getLevel(self):
        return self._getNumber(0)

    def setLevel(self, value):
        self._setNumber(0, value)
        return

    def getIsNew(self):
        return self._getBool(1)

    def setIsNew(self, value):
        self._setBool(1, value)
        return

    def getIsLocked(self):
        return self._getBool(2)

    def setIsLocked(self, value):
        self._setBool(2, value)
        return

    def getState(self):
        return StateEnum(self._getString(3))

    def setState(self, value):
        self._setString(3, value.value)
        return

    def getMissionCount(self):
        return self._getNumber(4)

    def setMissionCount(self, value):
        self._setNumber(4, value)
        return

    def getModifier(self):
        return self._getNumber(5)

    def setModifier(self, value):
        self._setNumber(5, value)
        return

    def getCompletedMissions(self):
        return self._getString(6)

    def setCompletedMissions(self, value):
        self._setString(6, value)
        return

    def _initialize(self):
        super(DifficultyItemModel, self)._initialize()
        self._addNumberProperty('level', 0)
        self._addBoolProperty('isNew', False)
        self._addBoolProperty('isLocked', False)
        self._addStringProperty('state')
        self._addNumberProperty('missionCount', 0)
        self._addNumberProperty('modifier', 0)
        self._addStringProperty('completedMissions', '')
        return
