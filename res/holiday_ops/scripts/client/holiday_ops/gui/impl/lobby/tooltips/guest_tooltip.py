# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/guest_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_guest_tooltip_model import HoGuestTooltipModel, GuestType

class GuestTooltip(ViewImpl):
    __slots__ = ('__guestType', )

    def __init__(self, guestType=GuestType.HO_SACK_OWNER.value):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_guest_tooltip())
        settings.model = HoGuestTooltipModel()
        self.__guestType = guestType
        super(GuestTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(GuestTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(GuestTooltip, self)._onLoading()
        with self.viewModel.transaction() as model:
            guestType = self.__getGuestType()
            model.setGuestType(guestType)
        return

    def __getGuestType(self):
        if self.__guestType == GuestType.HO_SACK_OWNER.value:
            return GuestType.HO_SACK_OWNER
        else:
            return
