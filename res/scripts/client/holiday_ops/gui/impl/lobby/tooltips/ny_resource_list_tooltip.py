# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_resource_list_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings, ViewModel
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_resource_list_tooltip_model import HoResourceListTooltipModel

class NyResourceListTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_resource_list_tooltip(), model=ViewModel())
        super(NyResourceListTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(NyResourceListTooltip, self).getViewModel()
