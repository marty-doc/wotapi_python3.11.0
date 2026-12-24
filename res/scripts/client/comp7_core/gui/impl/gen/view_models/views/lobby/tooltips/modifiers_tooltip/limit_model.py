# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/limit_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class LimitType(Enum):
    MIN = 'min'
    MAX = 'max'


class LimitModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(LimitModel, self).__init__(properties=properties, commands=commands)
        return

    def getLimitType(self):
        return LimitType(self._getString(0))

    def setLimitType(self, value):
        self._setString(0, value.value)
        return

    def getValue(self):
        return self._getReal(1)

    def setValue(self, value):
        self._setReal(1, value)
        return

    def _initialize(self):
        super(LimitModel, self)._initialize()
        self._addStringProperty('limitType')
        self._addRealProperty('value', 0.0)
        return
