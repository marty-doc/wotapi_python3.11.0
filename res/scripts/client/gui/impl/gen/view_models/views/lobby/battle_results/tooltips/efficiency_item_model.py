# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py
from enum import Enum
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class Unit(Enum):
    SEC = 'sec'
    COUNT = 'count'


class EfficiencyItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(EfficiencyItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getLabel(self):
        return self._getResource(0)

    def setLabel(self, value):
        self._setResource(0, value)
        return

    def getValue(self):
        return self._getReal(1)

    def setValue(self, value):
        self._setReal(1, value)
        return

    def getValueType(self):
        return self._getResource(2)

    def setValueType(self, value):
        self._setResource(2, value)
        return

    def _initialize(self):
        super(EfficiencyItemModel, self)._initialize()
        self._addResourceProperty('label', R.invalid())
        self._addRealProperty('value', 0.0)
        self._addResourceProperty('valueType', R.invalid())
        return
