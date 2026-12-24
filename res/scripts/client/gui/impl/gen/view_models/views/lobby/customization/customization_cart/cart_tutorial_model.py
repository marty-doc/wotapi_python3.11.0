# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/customization/customization_cart/cart_tutorial_model.py
from frameworks.wulf import ViewModel

class CartTutorialModel(ViewModel):
    __slots__ = ('onTutorialClose', )

    def __init__(self, properties=1, commands=1):
        super(CartTutorialModel, self).__init__(properties=properties, commands=commands)
        return

    def getShowProlongHint(self):
        return self._getBool(0)

    def setShowProlongHint(self, value):
        self._setBool(0, value)
        return

    def _initialize(self):
        super(CartTutorialModel, self)._initialize()
        self._addBoolProperty('showProlongHint', False)
        self.onTutorialClose = self._addCommand('onTutorialClose')
        return
