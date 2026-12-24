# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/winback/tooltips/selectable_reward_tooltip_model.py
from frameworks.wulf import ViewModel

class SelectableRewardTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(SelectableRewardTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getLevel(self):
        return self._getNumber(0)

    def setLevel(self, value):
        self._setNumber(0, value)
        return

    def getPurchaseDiscount(self):
        return self._getNumber(1)

    def setPurchaseDiscount(self, value):
        self._setNumber(1, value)
        return

    def getResearchDiscount(self):
        return self._getNumber(2)

    def setResearchDiscount(self, value):
        self._setNumber(2, value)
        return

    def getIsDiscount(self):
        return self._getBool(3)

    def setIsDiscount(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(SelectableRewardTooltipModel, self)._initialize()
        self._addNumberProperty('level', 0)
        self._addNumberProperty('purchaseDiscount', 0)
        self._addNumberProperty('researchDiscount', 0)
        self._addBoolProperty('isDiscount', False)
        return
