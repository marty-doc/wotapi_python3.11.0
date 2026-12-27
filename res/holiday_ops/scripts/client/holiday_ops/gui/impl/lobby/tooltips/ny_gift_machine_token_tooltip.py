# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_gift_machine_token_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from helpers import dependency
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_gift_machine_token_tooltip_model import HoGiftMachineTokenTooltipModel
from holiday_ops.skeletons.game_control import IHolidayOpsController

class NyGiftMachineTokenTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_gift_machine_token_tooltip())
        settings.model = HoGiftMachineTokenTooltipModel()
        settings.args = args
        settings.kwargs = kwargs
        super(NyGiftMachineTokenTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(NyGiftMachineTokenTooltip, self).getViewModel()

    def _initialize(self, *args, **kwargs):
        super(NyGiftMachineTokenTooltip, self)._initialize()
        _hoController = dependency.instance(IHolidayOpsController)
        with self.viewModel.transaction() as tx:
            tx.setTokenCount(_hoController.currencies.getCoinsCount())
        return
