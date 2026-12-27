# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.ui_kit.list_model import ListModel

class MapsBlacklistViewModel(ViewModel):
    __slots__ = ('onBackAction', 'onCloseEvent', 'onMapAddToBlacklistEvent', 'onMapRemoveFromBlacklistEvent',
                 'onFilterReset', 'onInitialized', 'onFilterClick', 'onShopOpenWotPlus',
                 'onShopOpenPremium')

    def __init__(self, properties=7, commands=9):
        super(MapsBlacklistViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def disabledMaps(self):
        return self._getViewModel(0)

    @staticmethod
    def getDisabledMapsType():
        return ListModel

    @property
    def mapsFilters(self):
        return self._getViewModel(1)

    @staticmethod
    def getMapsFiltersType():
        return ListModel

    @property
    def maps(self):
        return self._getViewModel(2)

    @staticmethod
    def getMapsType():
        return ListModel

    def getCooldownTime(self):
        return self._getNumber(3)

    def setCooldownTime(self, value):
        self._setNumber(3, value)
        return

    def getMapsSelected(self):
        return self._getNumber(4)

    def setMapsSelected(self, value):
        self._setNumber(4, value)
        return

    def getMapsTotal(self):
        return self._getNumber(5)

    def setMapsTotal(self, value):
        self._setNumber(5, value)
        return

    def getIsFilterApplied(self):
        return self._getBool(6)

    def setIsFilterApplied(self, value):
        self._setBool(6, value)
        return

    def _initialize(self):
        super(MapsBlacklistViewModel, self)._initialize()
        self._addViewModelProperty('disabledMaps', ListModel())
        self._addViewModelProperty('mapsFilters', ListModel())
        self._addViewModelProperty('maps', ListModel())
        self._addNumberProperty('cooldownTime', 0)
        self._addNumberProperty('mapsSelected', 0)
        self._addNumberProperty('mapsTotal', 0)
        self._addBoolProperty('isFilterApplied', False)
        self.onBackAction = self._addCommand('onBackAction')
        self.onCloseEvent = self._addCommand('onCloseEvent')
        self.onMapAddToBlacklistEvent = self._addCommand('onMapAddToBlacklistEvent')
        self.onMapRemoveFromBlacklistEvent = self._addCommand('onMapRemoveFromBlacklistEvent')
        self.onFilterReset = self._addCommand('onFilterReset')
        self.onInitialized = self._addCommand('onInitialized')
        self.onFilterClick = self._addCommand('onFilterClick')
        self.onShopOpenWotPlus = self._addCommand('onShopOpenWotPlus')
        self.onShopOpenPremium = self._addCommand('onShopOpenPremium')
        return
