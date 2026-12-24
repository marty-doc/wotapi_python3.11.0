# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/submodels/home_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.box_info_model import BoxInfoModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.submodels.statistics_model import StatisticsModel

class HomeViewModel(ViewModel):
    __slots__ = ('onInfoOpen', 'onBoxesOpen', 'onBuyBoxes', 'onAnimationStateChanged',
                 'onOpeningOptionChanged', 'onBoxOptionChanged', 'onClose', 'onResetError')

    def __init__(self, properties=11, commands=8):
        super(HomeViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def statistics(self):
        return self._getViewModel(0)

    @staticmethod
    def getStatisticsType():
        return StatisticsModel

    def getEventName(self):
        return self._getString(1)

    def setEventName(self, value):
        self._setString(1, value)
        return

    def getBoxesInfo(self):
        return self._getArray(2)

    def setBoxesInfo(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getBoxesInfoType():
        return BoxInfoModel

    def getOpeningOptions(self):
        return self._getArray(3)

    def setOpeningOptions(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getOpeningOptionsType():
        return int

    def getSelectedBoxOption(self):
        return self._getString(4)

    def setSelectedBoxOption(self, value):
        self._setString(4, value)
        return

    def getSelectedOpeningOption(self):
        return self._getNumber(5)

    def setSelectedOpeningOption(self, value):
        self._setNumber(5, value)
        return

    def getIsAnimationActive(self):
        return self._getBool(6)

    def setIsAnimationActive(self, value):
        self._setBool(6, value)
        return

    def getIsError(self):
        return self._getBool(7)

    def setIsError(self, value):
        self._setBool(7, value)
        return

    def getUseStats(self):
        return self._getBool(8)

    def setUseStats(self, value):
        self._setBool(8, value)
        return

    def getIsShopVisible(self):
        return self._getBool(9)

    def setIsShopVisible(self, value):
        self._setBool(9, value)
        return

    def getEventExpireTime(self):
        return self._getNumber(10)

    def setEventExpireTime(self, value):
        self._setNumber(10, value)
        return

    def _initialize(self):
        super(HomeViewModel, self)._initialize()
        self._addViewModelProperty('statistics', StatisticsModel())
        self._addStringProperty('eventName', '')
        self._addArrayProperty('boxesInfo', Array())
        self._addArrayProperty('openingOptions', Array())
        self._addStringProperty('selectedBoxOption', '')
        self._addNumberProperty('selectedOpeningOption', 0)
        self._addBoolProperty('isAnimationActive', False)
        self._addBoolProperty('isError', False)
        self._addBoolProperty('useStats', True)
        self._addBoolProperty('isShopVisible', False)
        self._addNumberProperty('eventExpireTime', 0)
        self.onInfoOpen = self._addCommand('onInfoOpen')
        self.onBoxesOpen = self._addCommand('onBoxesOpen')
        self.onBuyBoxes = self._addCommand('onBuyBoxes')
        self.onAnimationStateChanged = self._addCommand('onAnimationStateChanged')
        self.onOpeningOptionChanged = self._addCommand('onOpeningOptionChanged')
        self.onBoxOptionChanged = self._addCommand('onBoxOptionChanged')
        self.onClose = self._addCommand('onClose')
        self.onResetError = self._addCommand('onResetError')
        return
