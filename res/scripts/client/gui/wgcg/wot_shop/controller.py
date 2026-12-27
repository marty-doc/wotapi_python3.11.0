# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/wot_shop/controller.py
import logging, typing
from BWUtil import AsyncReturn
from helpers import dependency
from skeletons.gui.platform.product_fetch_controller import IWotShopFetchController
from skeletons.gui.platform.product_purchase_controller import IWotShopPurchaseController
from wg_async import wg_async, wg_await
_logger = logging.getLogger(__name__)
if typing.TYPE_CHECKING:
    from gui.platform.products_fetcher.wot_shop.fetch_result import WotShopFetchResult

class IShopController(object):

    def fetchProducts(self, storefront, forceFetch=False):
        raise NotImplementedError
        return

    def buyProduct(self, storefront, code):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return


class IWotShopController(IShopController):
    pass


class WotShopController(IWotShopController):
    __wotShopFetchController = dependency.descriptor(IWotShopFetchController)
    __wotShopPurchaseController = dependency.descriptor(IWotShopPurchaseController)

    @wg_async
    def fetchProducts(self, storefront, forceFetch=False):
        if forceFetch:
            self.__wotShopFetchController.reset()
        fetchResult = yield wg_await(self.__wotShopFetchController.getProducts(storefront=storefront, showWaiting=False))
        raise AsyncReturn(fetchResult.getData())
        return

    @wg_async
    def buyProduct(self, storefront, code, expectedPrice):
        result = yield wg_await(self.__wotShopPurchaseController.purchaseProduct(storefront, code, expectedPrice))
        raise AsyncReturn(result)
        return

    def fini(self):
        self.__wotShopFetchController.fini()
        return
