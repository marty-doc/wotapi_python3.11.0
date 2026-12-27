# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/product_price_model.py
from gui.impl.gen.view_models.common.price_item_model import PriceItemModel

class ProductPriceModel(PriceItemModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(ProductPriceModel, self).__init__(properties=properties, commands=commands)
        return

    def getDiscountValue(self):
        return self._getNumber(3)

    def setDiscountValue(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(ProductPriceModel, self)._initialize()
        self._addNumberProperty('discountValue', 0)
        return
