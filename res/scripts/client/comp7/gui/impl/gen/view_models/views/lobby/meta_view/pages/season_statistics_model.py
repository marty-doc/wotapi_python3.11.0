# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/season_statistics_model.py
from comp7.gui.impl.gen.view_models.views.lobby.meta_view.pages.statistics_model import StatisticsModel

class SeasonStatisticsModel(StatisticsModel):
    __slots__ = ()

    def __init__(self, properties=15, commands=0):
        super(SeasonStatisticsModel, self).__init__(properties=properties, commands=commands)
        return

    def getDayOfMaxRatingIndex(self):
        return self._getNumber(14)

    def setDayOfMaxRatingIndex(self, value):
        self._setNumber(14, value)
        return

    def _initialize(self):
        super(SeasonStatisticsModel, self)._initialize()
        self._addNumberProperty('dayOfMaxRatingIndex', 0)
        return
