# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/lobby/tooltips/rank_inactivity_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.rank_inactivity_tooltip_model import RankInactivityTooltipModel
from gui.impl.pub import ViewImpl
from comp7.gui.impl.lobby.comp7_helpers import comp7_shared
from helpers import dependency
from skeletons.gui.game_control import IComp7Controller

class RankInactivityTooltip(ViewImpl):
    __slots__ = ()
    __comp7Controller = dependency.descriptor(IComp7Controller)

    def __init__(self, layoutID=R.views.comp7.mono.lobby.tooltips.rank_inactivity_tooltip()):
        settings = ViewSettings(layoutID)
        settings.model = RankInactivityTooltipModel()
        super(RankInactivityTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(RankInactivityTooltip, self).getViewModel()

    def _initialize(self, *args, **kwargs):
        super(RankInactivityTooltip, self)._initialize(*args, **kwargs)
        playerDivision = comp7_shared.getPlayerDivision()
        rank = comp7_shared.getRankEnumValue(playerDivision)
        divisionByRank = comp7_shared.getPlayerDivisionByRankAndIndex(rank, playerDivision.index)
        self.viewModel.setRankInactivityCount(self.__comp7Controller.activityPoints)
        self.viewModel.setRankInactivityPointsCount(divisionByRank.ratingPointsPenalty)
        return
