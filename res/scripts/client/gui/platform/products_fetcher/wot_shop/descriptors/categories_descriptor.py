# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/platform/products_fetcher/wot_shop/descriptors/categories_descriptor.py
from gui.platform.products_fetcher.product_descriptor import ProductDescriptor

class CategoriesDescriptor(ProductDescriptor):

    @property
    def code(self):
        return self._getFromParams('code', '')

    @property
    def metadata(self):
        return self._getFromParams('metadata', {})
