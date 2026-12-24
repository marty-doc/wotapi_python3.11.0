# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_banner_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class OfferBannerModel(ViewModel):
    __slots__ = ('onSelect', 'onClose')

    def __init__(self, properties=4, commands=2):
        super(OfferBannerModel, self).__init__(properties=properties, commands=commands)
        return

    def getTitle(self):
        return self._getResource(0)

    def setTitle(self, value):
        self._setResource(0, value)
        return

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getDescription(self):
        return self._getString(2)

    def setDescription(self, value):
        self._setString(2, value)
        return

    def getIcon(self):
        return self._getString(3)

    def setIcon(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(OfferBannerModel, self)._initialize()
        self._addResourceProperty('title', R.invalid())
        self._addStringProperty('name', '')
        self._addStringProperty('description', '')
        self._addStringProperty('icon', '')
        self.onSelect = self._addCommand('onSelect')
        self.onClose = self._addCommand('onClose')
        return
