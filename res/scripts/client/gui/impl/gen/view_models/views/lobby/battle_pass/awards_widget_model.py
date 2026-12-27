# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/awards_widget_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.battle_pass.collection_entry_point_view_model import CollectionEntryPointViewModel

class AwardsWidgetModel(ViewModel):
    __slots__ = ('onBpcoinClick', 'onTakeRewardsClick', 'showTankmen', 'showTickets',
                 'showTalers')

    def __init__(self, properties=10, commands=5):
        super(AwardsWidgetModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def collectionEntryPoint(self):
        return self._getViewModel(0)

    @staticmethod
    def getCollectionEntryPointType():
        return CollectionEntryPointViewModel

    def getTalerCount(self):
        return self._getNumber(1)

    def setTalerCount(self, value):
        self._setNumber(1, value)
        return

    def getNotChosenRewardCount(self):
        return self._getNumber(2)

    def setNotChosenRewardCount(self, value):
        self._setNumber(2, value)
        return

    def getBpcoinCount(self):
        return self._getNumber(3)

    def setBpcoinCount(self, value):
        self._setNumber(3, value)
        return

    def getTicketsCount(self):
        return self._getNumber(4)

    def setTicketsCount(self, value):
        self._setNumber(4, value)
        return

    def getIsChooseRewardsEnabled(self):
        return self._getBool(5)

    def setIsChooseRewardsEnabled(self, value):
        self._setBool(5, value)
        return

    def getTankmenScreenID(self):
        return self._getNumber(6)

    def setTankmenScreenID(self, value):
        self._setNumber(6, value)
        return

    def getIsTalerEnabled(self):
        return self._getBool(7)

    def setIsTalerEnabled(self, value):
        self._setBool(7, value)
        return

    def getIsBpCoinEnabled(self):
        return self._getBool(8)

    def setIsBpCoinEnabled(self, value):
        self._setBool(8, value)
        return

    def getIsTicketsEnabled(self):
        return self._getBool(9)

    def setIsTicketsEnabled(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(AwardsWidgetModel, self)._initialize()
        self._addViewModelProperty('collectionEntryPoint', CollectionEntryPointViewModel())
        self._addNumberProperty('talerCount', 0)
        self._addNumberProperty('notChosenRewardCount', 0)
        self._addNumberProperty('bpcoinCount', 0)
        self._addNumberProperty('ticketsCount', 0)
        self._addBoolProperty('isChooseRewardsEnabled', True)
        self._addNumberProperty('tankmenScreenID', 0)
        self._addBoolProperty('isTalerEnabled', False)
        self._addBoolProperty('isBpCoinEnabled', False)
        self._addBoolProperty('isTicketsEnabled', False)
        self.onBpcoinClick = self._addCommand('onBpcoinClick')
        self.onTakeRewardsClick = self._addCommand('onTakeRewardsClick')
        self.showTankmen = self._addCommand('showTankmen')
        self.showTickets = self._addCommand('showTickets')
        self.showTalers = self._addCommand('showTalers')
        return
