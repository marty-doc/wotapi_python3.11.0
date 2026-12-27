# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R
from gui.impl.gen.view_models.common.price_model import PriceModel

class ConfirmedItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(ConfirmedItemModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def demountPrice(self):
        return self._getViewModel(0)

    @staticmethod
    def getDemountPriceType():
        return PriceModel

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getImageSource(self):
        return self._getResource(2)

    def setImageSource(self, value):
        self._setResource(2, value)
        return

    def getOverlayType(self):
        return self._getString(3)

    def setOverlayType(self, value):
        self._setString(3, value)
        return

    def getHighlightType(self):
        return self._getString(4)

    def setHighlightType(self, value):
        self._setString(4, value)
        return

    def getOptItemDescKey(self):
        return self._getString(5)

    def setOptItemDescKey(self, value):
        self._setString(5, value)
        return

    def getLevel(self):
        return self._getNumber(6)

    def setLevel(self, value):
        self._setNumber(6, value)
        return

    def _initialize(self):
        super(ConfirmedItemModel, self)._initialize()
        self._addViewModelProperty('demountPrice', PriceModel())
        self._addStringProperty('name', '')
        self._addResourceProperty('imageSource', R.invalid())
        self._addStringProperty('overlayType', '')
        self._addStringProperty('highlightType', '')
        self._addStringProperty('optItemDescKey', '')
        self._addNumberProperty('level', 0)
        return
