# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/client_web_api/shop/stats.py
from __future__ import absolute_import
from gui.ClientUpdateManager import g_clientUpdateManager
from gui.shared.money import Currency
from helpers import dependency
from skeletons.gui.game_control import IWalletController
from skeletons.gui.shared import IItemsCache
from web.client_web_api.api import C2WHandler, c2w
from web.common import formatWalletCurrencyStatuses, formatBalance

class BalanceEventHandler(C2WHandler):
    __walletController = dependency.descriptor(IWalletController)
    __itemsCache = dependency.descriptor(IItemsCache)

    def init(self):
        super(BalanceEventHandler, self).init()
        self.__walletController.onWalletStatusChanged += self.__onWalletUpdate
        g_clientUpdateManager.addCallbacks({('stats.{}').format(c): self.__onBalanceUpdate for c in Currency.ALL})
        g_clientUpdateManager.addCallback('stats.freeXP', self.__onBalanceUpdate)
        g_clientUpdateManager.addCallbacks({'cache.dynamicCurrencies': (self.__onBalanceUpdate)})
        return

    def fini(self):
        g_clientUpdateManager.removeObjectCallbacks(self, force=True)
        self.__walletController.onWalletStatusChanged -= self.__onWalletUpdate
        super(BalanceEventHandler, self).fini()
        return

    @c2w(name='balance_update')
    def __onBalanceUpdate(self, *_):
        return formatBalance(self.__itemsCache.items.stats)

    @c2w(name='wallet_update')
    def __onWalletUpdate(self, *_):
        return formatWalletCurrencyStatuses(wallet=self.__walletController, itemsCache=self.__itemsCache)
