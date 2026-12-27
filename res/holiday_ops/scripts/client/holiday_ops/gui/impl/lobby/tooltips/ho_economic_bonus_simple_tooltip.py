# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_economic_bonus_simple_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_economic_bonus_simple_tooltip_model import HoEconomicBonusSimpleTooltipModel

class HOEconomicBonusSimpleTooltip(ViewImpl):

    def __init__(self, header, body):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_economic_bonus_simple_tooltip())
        settings.model = HoEconomicBonusSimpleTooltipModel()
        self.__header = header
        self.__body = body
        super(HOEconomicBonusSimpleTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(HOEconomicBonusSimpleTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(HOEconomicBonusSimpleTooltip, self)._onLoading()
        with self.viewModel.transaction() as model:
            model.setHeader(self.__header)
            model.setBody(self.__body)
        return
