# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py
from comp7.gui.impl.gen.view_models.views.lobby.enums import Rank, SeasonName
from frameworks.wulf import ViewModel

class SeasonResult(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(SeasonResult, self).__init__(properties=properties, commands=commands)
        return

    def getSeasonName(self):
        return SeasonName(self._getString(0))

    def setSeasonName(self, value):
        self._setString(0, value.value)
        return

    def getRank(self):
        return Rank(self._getNumber(1))

    def setRank(self, value):
        self._setNumber(1, value.value)
        return

    def getSeasonPointsCount(self):
        return self._getNumber(2)

    def setSeasonPointsCount(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(SeasonResult, self)._initialize()
        self._addStringProperty('seasonName')
        self._addNumberProperty('rank')
        self._addNumberProperty('seasonPointsCount', 0)
        return
