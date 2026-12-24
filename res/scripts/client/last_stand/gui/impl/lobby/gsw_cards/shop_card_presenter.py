# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/shop_card_presenter.py
from __future__ import absolute_import
from gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter import UserMissionChildPresenter
from gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner import TooltipPositionerMixin
from gui.impl.pub.view_component import ViewComponent
from last_stand.gui.impl.gen.view_models.views.lobby.widgets.shop_card_view_model import ShopCardViewModel
from last_stand.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl import LastStandOverlapCtrlMixin
from last_stand.gui.shared.event_dispatcher import showLSShopAll

class ShopCardPresenter(UserMissionChildPresenter, TooltipPositionerMixin, LastStandOverlapCtrlMixin, ViewComponent[ShopCardViewModel]):

    def __init__(self):
        super(ShopCardPresenter, self).__init__(model=ShopCardViewModel)
        return

    def _onLoading(self, *args, **kwargs):
        self.initOverlapCtrl()
        super(ShopCardPresenter, self)._onLoading(*args, **kwargs)
        return

    def _getEvents(self):
        return super(ShopCardPresenter, self)._getEvents() + (
         (
          self.getViewModel().onClick, self.__onClick),)

    def __onClick(self):
        showLSShopAll()
        return
