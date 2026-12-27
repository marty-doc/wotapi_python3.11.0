# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/year_model.py
from enum import IntEnum
from frameworks.wulf import ViewModel

class YearState(IntEnum):
    NOTSTARTED = 0
    ACTIVE = 1
    OFFSEASON = 3
    FINISHED = 4


class YearModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(YearModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return YearState(self._getNumber(0))

    def setState(self, value):
        self._setNumber(0, value.value)
        return

    def _initialize(self):
        super(YearModel, self)._initialize()
        self._addNumberProperty('state')
        return
