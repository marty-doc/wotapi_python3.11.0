# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class PrestigeLevelGrade(Enum):
    IRON = 'iron'
    BRONZE = 'bronze'
    SILVER = 'silver'
    GOLD = 'gold'
    ENAMEL = 'enamel'
    MAXIMUM = 'prestige'
    UNDEFINED = 'undefined'


class PrestigeEmblemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(PrestigeEmblemModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return PrestigeLevelGrade(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def getLevel(self):
        return self._getNumber(1)

    def setLevel(self, value):
        self._setNumber(1, value)
        return

    def getGrade(self):
        return self._getNumber(2)

    def setGrade(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(PrestigeEmblemModel, self)._initialize()
        self._addStringProperty('type')
        self._addNumberProperty('level', 0)
        self._addNumberProperty('grade', -1)
        return
