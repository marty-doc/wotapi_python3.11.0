# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/platform/product_purchase_controller.py
from __future__ import absolute_import
from collections import namedtuple
WotShopPrice = namedtuple('WotShopPrice', ('currency', 'value'))

class IWotShopPurchaseController(object):

    def purchaseProduct(self, storefront, productCode, productPrice):
        raise NotImplementedError
        return
