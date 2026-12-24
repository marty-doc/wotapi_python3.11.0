# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/random_resource_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_random_resource_tooltip_model import HoRandomResourceTooltipModel

class RandomResourceTooltip(ViewImpl):

    def __init__(self, *args):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_random_resource_tooltip(), model=HoRandomResourceTooltipModel(), args=args)
        super(RandomResourceTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(RandomResourceTooltip, self).getViewModel()

    def _onLoading(self, resourceValue, isShownFromStore):
        super(RandomResourceTooltip, self)._onLoading()
        with self.viewModel.transaction() as model:
            model.setResourceValue(resourceValue)
            model.setIsShownFromStore(isShownFromStore)
        return
