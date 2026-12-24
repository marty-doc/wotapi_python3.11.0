# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class DialogPricesTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(DialogPricesTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getValueMainCost(self):
        return self._getString(0)

    def setValueMainCost(self, value):
        self._setString(0, value)
        return

    def getIconMainCost(self):
        return self._getResource(1)

    def setIconMainCost(self, value):
        self._setResource(1, value)
        return

    def getLabelMainCost(self):
        return self._getResource(2)

    def setLabelMainCost(self, value):
        self._setResource(2, value)
        return

    def getValueAdditionalCost(self):
        return self._getString(3)

    def setValueAdditionalCost(self, value):
        self._setString(3, value)
        return

    def getIconAdditionalCost(self):
        return self._getResource(4)

    def setIconAdditionalCost(self, value):
        self._setResource(4, value)
        return

    def getLabelAdditionalCost(self):
        return self._getResource(5)

    def setLabelAdditionalCost(self, value):
        self._setResource(5, value)
        return

    def getTotalCost(self):
        return self._getString(6)

    def setTotalCost(self, value):
        self._setString(6, value)
        return

    def getLabelTotalCost(self):
        return self._getResource(7)

    def setLabelTotalCost(self, value):
        self._setResource(7, value)
        return

    def _initialize(self):
        super(DialogPricesTooltipModel, self)._initialize()
        self._addStringProperty('valueMainCost', '0')
        self._addResourceProperty('iconMainCost', R.invalid())
        self._addResourceProperty('labelMainCost', R.invalid())
        self._addStringProperty('valueAdditionalCost', '0')
        self._addResourceProperty('iconAdditionalCost', R.invalid())
        self._addResourceProperty('labelAdditionalCost', R.invalid())
        self._addStringProperty('totalCost', '0')
        self._addResourceProperty('labelTotalCost', R.invalid())
        return
