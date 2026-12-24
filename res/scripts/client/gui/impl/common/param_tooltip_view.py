# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/common/param_tooltip_view.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen.view_models.views.param_tooltip_model import ParamTooltipModel
from gui.impl.pub import ViewImpl

class ParamTooltipView(ViewImpl):

    def __init__(self, tooltipType, params, resId):
        settings = ViewSettings(layoutID=resId, model=ParamTooltipModel())
        self._tooltipType = tooltipType
        self._params = params
        super(ParamTooltipView, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(ParamTooltipView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(ParamTooltipView, self)._onLoading(*args, **kwargs)
        with self.viewModel.transaction() as model:
            model.setType(self._tooltipType)
            model.setParams(self._params)
        return
