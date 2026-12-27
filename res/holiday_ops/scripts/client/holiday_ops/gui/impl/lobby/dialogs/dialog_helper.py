# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/dialog_helper.py
from __future__ import absolute_import
from frameworks.wulf.view.array import fillViewModelsArray
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.balance_model import BalanceModel
from helpers import dependency
from skeletons.gui.shared import IItemsCache

@dependency.replace_none_kwargs(itemsCache=IItemsCache)
def initBalance(balanceArray, currencies, itemsCache=None):
    money = itemsCache.items.stats.money
    currencyModelsList = []
    for currency in currencies:
        cur = BalanceModel()
        cur.setCurrency(currency)
        cur.setAmount(money.get(currency, 0))
        currencyModelsList.append(cur)

    fillViewModelsArray(currencyModelsList, balanceArray)
    return
