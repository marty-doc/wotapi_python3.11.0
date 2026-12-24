# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/platform/products_fetcher/wot_shop/descriptors/account_limits_descriptor.py
from gui.platform.products_fetcher.product_descriptor import ProductDescriptor

class AccountLimitsDescriptor(ProductDescriptor):

    @property
    def limitedQuantity(self):
        return self._getFromParams('limited_quantity', {})

    @property
    def purchaseAllowed(self):
        return self.limitedQuantity['purchase_allowed']

    @property
    def personalCount(self):
        return self.limitedQuantity['personal_count']

    @property
    def personalLimit(self):
        return self.limitedQuantity['personal_limit']
