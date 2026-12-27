# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_market_discount_tooltip_model.py
from frameworks.wulf import ViewModel

class HoMarketDiscountTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(HoMarketDiscountTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getDiscount(self):
        return self._getNumber(0)

    def setDiscount(self, value):
        self._setNumber(0, value)
        return

    def getCollection(self):
        return self._getString(1)

    def setCollection(self, value):
        self._setString(1, value)
        return

    def getYear(self):
        return self._getString(2)

    def setYear(self, value):
        self._setString(2, value)
        return

    def getPrevNYLevel(self):
        return self._getNumber(3)

    def setPrevNYLevel(self, value):
        self._setNumber(3, value)
        return

    def getCurrentToysCount(self):
        return self._getNumber(4)

    def setCurrentToysCount(self, value):
        self._setNumber(4, value)
        return

    def getTotalToysCount(self):
        return self._getNumber(5)

    def setTotalToysCount(self, value):
        self._setNumber(5, value)
        return

    def _initialize(self):
        super(HoMarketDiscountTooltipModel, self)._initialize()
        self._addNumberProperty('discount', 0)
        self._addStringProperty('collection', '')
        self._addStringProperty('year', '')
        self._addNumberProperty('prevNYLevel', 0)
        self._addNumberProperty('currentToysCount', 0)
        self._addNumberProperty('totalToysCount', 0)
        return
