# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/platform/products_fetcher/wot_shop/controller.py
import logging
from gui.platform.products_fetcher.controller import ProductsFetchController
from gui.platform.products_fetcher.wot_shop.descriptors.account_limits_descriptor import AccountLimitsDescriptor
from gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor import CategoriesDescriptor
from gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor import ProductDescriptor
from gui.platform.products_fetcher.wot_shop.fetch_result import WotShopFetchResult
from gui.wgcg.wot_shop.contexts import WotShopGetStorefrontProductsCtx
from skeletons.gui.platform.product_fetch_controller import IWotShopFetchController
_logger = logging.getLogger(__name__)

class WotShopFetcherController(ProductsFetchController, IWotShopFetchController):
    platformFetchCtx = WotShopGetStorefrontProductsCtx
    productDescriptor = ProductDescriptor
    accountLimitsDescriptor = AccountLimitsDescriptor
    categoriesDescriptor = CategoriesDescriptor
    dataGetKey = 'data'
    downloadRequired = False

    @property
    def _fetchResultType(self):
        return WotShopFetchResult

    def _createDescriptors(self, data):
        self._fetchResult.setProducts(map(self.productDescriptor, data['items']))
        self._fetchResult.setAccountLimits(map(self.accountLimitsDescriptor, data['account_limits']))
        self._fetchResult.setCategories(map(self.categoriesDescriptor, data['categories']))
        return

    def getProducts(self, showWaiting=True, **kwargs):
        self.platformParams.storefront = kwargs['storefront']
        return super(WotShopFetcherController, self).getProducts(showWaiting)
