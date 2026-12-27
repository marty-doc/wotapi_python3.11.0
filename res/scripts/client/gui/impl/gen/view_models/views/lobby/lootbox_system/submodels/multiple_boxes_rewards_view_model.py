# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/submodels/multiple_boxes_rewards_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.bonus_model import BonusModel

class MultipleBoxesRewardsViewModel(ViewModel):
    __slots__ = ('onOpen', 'onGoBack', 'onPreview', 'onBuyBoxes', 'onAnimationStateChanged',
                 'onVideoPlaying', 'onClose')

    def __init__(self, properties=11, commands=7):
        super(MultipleBoxesRewardsViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getEventName(self):
        return self._getString(0)

    def setEventName(self, value):
        self._setString(0, value)
        return

    def getBoxCategory(self):
        return self._getString(1)

    def setBoxCategory(self, value):
        self._setString(1, value)
        return

    def getIsReopen(self):
        return self._getBool(2)

    def setIsReopen(self, value):
        self._setBool(2, value)
        return

    def getBoxesCount(self):
        return self._getNumber(3)

    def setBoxesCount(self, value):
        self._setNumber(3, value)
        return

    def getBoxesCountToGuaranteed(self):
        return self._getNumber(4)

    def setBoxesCountToGuaranteed(self, value):
        self._setNumber(4, value)
        return

    def getOpeningCount(self):
        return self._getNumber(5)

    def setOpeningCount(self, value):
        self._setNumber(5, value)
        return

    def getIsAnimationActive(self):
        return self._getBool(6)

    def setIsAnimationActive(self, value):
        self._setBool(6, value)
        return

    def getIsAwaitingResponse(self):
        return self._getBool(7)

    def setIsAwaitingResponse(self, value):
        self._setBool(7, value)
        return

    def getIsWindowAccessible(self):
        return self._getBool(8)

    def setIsWindowAccessible(self, value):
        self._setBool(8, value)
        return

    def getIsShopVisible(self):
        return self._getBool(9)

    def setIsShopVisible(self, value):
        self._setBool(9, value)
        return

    def getBonuses(self):
        return self._getArray(10)

    def setBonuses(self, value):
        self._setArray(10, value)
        return

    @staticmethod
    def getBonusesType():
        return Array[BonusModel]

    def _initialize(self):
        super(MultipleBoxesRewardsViewModel, self)._initialize()
        self._addStringProperty('eventName', '')
        self._addStringProperty('boxCategory', '')
        self._addBoolProperty('isReopen', False)
        self._addNumberProperty('boxesCount', 0)
        self._addNumberProperty('boxesCountToGuaranteed', 0)
        self._addNumberProperty('openingCount', 0)
        self._addBoolProperty('isAnimationActive', False)
        self._addBoolProperty('isAwaitingResponse', False)
        self._addBoolProperty('isWindowAccessible', False)
        self._addBoolProperty('isShopVisible', False)
        self._addArrayProperty('bonuses', Array())
        self.onOpen = self._addCommand('onOpen')
        self.onGoBack = self._addCommand('onGoBack')
        self.onPreview = self._addCommand('onPreview')
        self.onBuyBoxes = self._addCommand('onBuyBoxes')
        self.onAnimationStateChanged = self._addCommand('onAnimationStateChanged')
        self.onVideoPlaying = self._addCommand('onVideoPlaying')
        self.onClose = self._addCommand('onClose')
        return
