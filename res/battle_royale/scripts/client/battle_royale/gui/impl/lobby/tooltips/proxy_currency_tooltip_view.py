# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/proxy_currency_tooltip_view.py
from __future__ import absolute_import
from battle_royale.gui.impl.gen.view_models.views.lobby.enums import CoinType
from battle_royale.gui.impl.gen.view_models.views.lobby.tooltips.proxy_currency_tooltip_view_model import ProxyCurrencyTooltipViewModel
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl

class ProxyCurrencyTooltipView(ViewImpl):

    def __init__(self):
        settings = ViewSettings(R.views.battle_royale.mono.lobby.tooltips.proxy_currency_tooltip())
        settings.model = ProxyCurrencyTooltipViewModel()
        super(ProxyCurrencyTooltipView, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(ProxyCurrencyTooltipView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(ProxyCurrencyTooltipView, self)._onLoading(args, kwargs)
        with self.viewModel.transaction() as tx:
            tx.setCoinType(CoinType.STPCOIN)
        return
