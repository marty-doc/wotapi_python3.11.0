# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/submodels/single_box_rewards_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.bonus_model import BonusModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.box_reroll_model import BoxRerollModel

class SingleBoxRewardsViewModel(ViewModel):
    __slots__ = ('onOpen', 'onGoBack', 'onPreview', 'onBuyBoxes', 'onAnimationStateChanged',
                 'onVideoPlaying', 'onClose', 'onReroll', 'onRerollDialogOpen')

    def __init__(self, properties=14, commands=9):
        super(SingleBoxRewardsViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def bonuses(self):
        return self._getViewModel(0)

    @staticmethod
    def getBonusesType():
        return BonusModel

    @property
    def extraBonuses(self):
        return self._getViewModel(1)

    @staticmethod
    def getExtraBonusesType():
        return BonusModel

    @property
    def reroll(self):
        return self._getViewModel(2)

    @staticmethod
    def getRerollType():
        return BoxRerollModel

    def getEventName(self):
        return self._getString(3)

    def setEventName(self, value):
        self._setString(3, value)
        return

    def getBoxCategory(self):
        return self._getString(4)

    def setBoxCategory(self, value):
        self._setString(4, value)
        return

    def getIsReopen(self):
        return self._getBool(5)

    def setIsReopen(self, value):
        self._setBool(5, value)
        return

    def getBoxesCount(self):
        return self._getNumber(6)

    def setBoxesCount(self, value):
        self._setNumber(6, value)
        return

    def getBoxesCountToGuaranteed(self):
        return self._getNumber(7)

    def setBoxesCountToGuaranteed(self, value):
        self._setNumber(7, value)
        return

    def getIsAnimationActive(self):
        return self._getBool(8)

    def setIsAnimationActive(self, value):
        self._setBool(8, value)
        return

    def getIsAwaitingResponse(self):
        return self._getBool(9)

    def setIsAwaitingResponse(self, value):
        self._setBool(9, value)
        return

    def getIsRerollConfirmed(self):
        return self._getBool(10)

    def setIsRerollConfirmed(self, value):
        self._setBool(10, value)
        return

    def getRerollDialogRequired(self):
        return self._getBool(11)

    def setRerollDialogRequired(self, value):
        self._setBool(11, value)
        return

    def getIsWindowAccessible(self):
        return self._getBool(12)

    def setIsWindowAccessible(self, value):
        self._setBool(12, value)
        return

    def getIsShopVisible(self):
        return self._getBool(13)

    def setIsShopVisible(self, value):
        self._setBool(13, value)
        return

    def _initialize(self):
        super(SingleBoxRewardsViewModel, self)._initialize()
        self._addViewModelProperty('bonuses', UserListModel())
        self._addViewModelProperty('extraBonuses', UserListModel())
        self._addViewModelProperty('reroll', BoxRerollModel())
        self._addStringProperty('eventName', '')
        self._addStringProperty('boxCategory', '')
        self._addBoolProperty('isReopen', False)
        self._addNumberProperty('boxesCount', 0)
        self._addNumberProperty('boxesCountToGuaranteed', 0)
        self._addBoolProperty('isAnimationActive', False)
        self._addBoolProperty('isAwaitingResponse', False)
        self._addBoolProperty('isRerollConfirmed', False)
        self._addBoolProperty('rerollDialogRequired', False)
        self._addBoolProperty('isWindowAccessible', False)
        self._addBoolProperty('isShopVisible', False)
        self.onOpen = self._addCommand('onOpen')
        self.onGoBack = self._addCommand('onGoBack')
        self.onPreview = self._addCommand('onPreview')
        self.onBuyBoxes = self._addCommand('onBuyBoxes')
        self.onAnimationStateChanged = self._addCommand('onAnimationStateChanged')
        self.onVideoPlaying = self._addCommand('onVideoPlaying')
        self.onClose = self._addCommand('onClose')
        self.onReroll = self._addCommand('onReroll')
        self.onRerollDialogOpen = self._addCommand('onRerollDialogOpen')
        return
