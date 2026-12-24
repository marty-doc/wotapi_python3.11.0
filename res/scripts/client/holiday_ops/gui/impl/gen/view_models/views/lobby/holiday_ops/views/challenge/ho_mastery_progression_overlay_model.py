# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_mastery_progression_overlay_model.py
from frameworks.wulf import Array
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_purchase_model import HoPurchaseModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.ho_mastery_progression_model import HoMasteryProgressionModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.mastery_reward_item_model import MasteryRewardItemModel

class HoMasteryProgressionOverlayModel(HoPurchaseModel):
    __slots__ = ('onGoToPetDen', 'onPreviewShow')

    def __init__(self, properties=12, commands=4):
        super(HoMasteryProgressionOverlayModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def masteryProgression(self):
        return self._getViewModel(5)

    @staticmethod
    def getMasteryProgressionType():
        return HoMasteryProgressionModel

    def getIsPetSystemEnabled(self):
        return self._getBool(6)

    def setIsPetSystemEnabled(self, value):
        self._setBool(6, value)
        return

    def getPriceWithDiscount(self):
        return self._getNumber(7)

    def setPriceWithDiscount(self, value):
        self._setNumber(7, value)
        return

    def getDiscountPercent(self):
        return self._getNumber(8)

    def setDiscountPercent(self, value):
        self._setNumber(8, value)
        return

    def getIsPurchasableReward(self):
        return self._getBool(9)

    def setIsPurchasableReward(self, value):
        self._setBool(9, value)
        return

    def getAdditionalRewards(self):
        return self._getArray(10)

    def setAdditionalRewards(self, value):
        self._setArray(10, value)
        return

    @staticmethod
    def getAdditionalRewardsType():
        return MasteryRewardItemModel

    def getMainReward(self):
        return self._getArray(11)

    def setMainReward(self, value):
        self._setArray(11, value)
        return

    @staticmethod
    def getMainRewardType():
        return MasteryRewardItemModel

    def _initialize(self):
        super(HoMasteryProgressionOverlayModel, self)._initialize()
        self._addViewModelProperty('masteryProgression', HoMasteryProgressionModel())
        self._addBoolProperty('isPetSystemEnabled', True)
        self._addNumberProperty('priceWithDiscount', 0)
        self._addNumberProperty('discountPercent', 0)
        self._addBoolProperty('isPurchasableReward', False)
        self._addArrayProperty('additionalRewards', Array())
        self._addArrayProperty('mainReward', Array())
        self.onGoToPetDen = self._addCommand('onGoToPetDen')
        self.onPreviewShow = self._addCommand('onPreviewShow')
        return
