# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/wot_shop/handlers.py
from gui.wgcg.base.handlers import RequestHandlers
from gui.wgcg.settings import WebRequestDataType

class WotShopRequestHandlers(RequestHandlers):

    def get(self):
        handlers = {(WebRequestDataType.WOT_SHOP_GET_STOREFRONT_PRODUCTS): (self.__getStorefrontProducts), 
           (WebRequestDataType.WOT_SHOP_BUY_STOREFRONT_PRODUCT): (self.__buyStorefrontProduct)}
        return handlers

    def __getStorefrontProducts(self, ctx, callback):
        return self._requester.doRequestEx(ctx, callback, ('wot_shop', 'get_storefront_products'), ctx)

    def __buyStorefrontProduct(self, ctx, callback):
        return self._requester.doRequestEx(ctx, callback, ('wot_shop', 'buy_storefront_product'), ctx)
