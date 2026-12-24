# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/summary_statistics_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class SummaryStatisticsType(Enum):
    BATTLES = 'battles'
    DAMAGE = 'damage'
    MAXPRESTIGEPOINTS = 'maxPrestigePoints'
    MAXFRAGS = 'maxFrags'
    WINSERIES = 'winSeries'


class SummaryStatisticsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(SummaryStatisticsModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return SummaryStatisticsType(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def getMain(self):
        return self._getNumber(1)

    def setMain(self, value):
        self._setNumber(1, value)
        return

    def getAdditional(self):
        return self._getReal(2)

    def setAdditional(self, value):
        self._setReal(2, value)
        return

    def _initialize(self):
        super(SummaryStatisticsModel, self)._initialize()
        self._addStringProperty('type')
        self._addNumberProperty('main', 0)
        self._addRealProperty('additional', 0.0)
        return
