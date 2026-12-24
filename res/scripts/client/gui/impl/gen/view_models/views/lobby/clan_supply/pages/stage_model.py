# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/pages/stage_model.py
from enum import IntEnum
from frameworks.wulf import ViewModel

class StageStatus(IntEnum):
    AVAILABLE = 0
    DISABLED = 1
    OPENED = 2


class StageModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(StageModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getNumber(0)

    def setId(self, value):
        self._setNumber(0, value)
        return

    def getStatus(self):
        return StageStatus(self._getNumber(1))

    def setStatus(self, value):
        self._setNumber(1, value.value)
        return

    def getIsPremium(self):
        return self._getBool(2)

    def setIsPremium(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(StageModel, self)._initialize()
        self._addNumberProperty('id', 0)
        self._addNumberProperty('status')
        self._addBoolProperty('isPremium', False)
        return
