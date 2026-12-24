# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/task_conditions_model.py
from frameworks.wulf import ViewModel

class TaskConditionsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(TaskConditionsModel, self).__init__(properties=properties, commands=commands)
        return

    def getCondition(self):
        return self._getString(0)

    def setCondition(self, value):
        self._setString(0, value)
        return

    def getLastValue(self):
        return self._getNumber(1)

    def setLastValue(self, value):
        self._setNumber(1, value)
        return

    def getCurrentValue(self):
        return self._getNumber(2)

    def setCurrentValue(self, value):
        self._setNumber(2, value)
        return

    def getMaxValue(self):
        return self._getNumber(3)

    def setMaxValue(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(TaskConditionsModel, self)._initialize()
        self._addStringProperty('condition', '')
        self._addNumberProperty('lastValue', 0)
        self._addNumberProperty('currentValue', 0)
        self._addNumberProperty('maxValue', 0)
        return
