# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/proxy_currency_tooltip_view_model.py
from battle_royale.gui.impl.gen.view_models.views.lobby.enums import CoinType
from frameworks.wulf import ViewModel

class ProxyCurrencyTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(ProxyCurrencyTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getCoinType(self):
        return CoinType(self._getString(0))

    def setCoinType(self, value):
        self._setString(0, value.value)
        return

    def _initialize(self):
        super(ProxyCurrencyTooltipViewModel, self)._initialize()
        self._addStringProperty('coinType')
        return
