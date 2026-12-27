# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/collection/collection_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.collection.item_model import ItemModel
from gui.impl.gen.view_models.views.lobby.collection.page_backgrounds_model import PageBackgroundsModel
from gui.impl.gen.view_models.views.lobby.collection.reward_info_model import RewardInfoModel
from gui.impl.gen.view_models.views.lobby.collection.tab_model import TabModel

class CollectionViewModel(ViewModel):
    __slots__ = ('onViewLoaded', 'onSetItemReceived', 'onSetRewardReceived', 'onSetProgressItemsReceived',
                 'onOpenItemPreview', 'onFinishTutorial', 'onTabSelected', 'onPageChanged',
                 'onClose')

    def __init__(self, properties=14, commands=9):
        super(CollectionViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBackButtonText(self):
        return self._getString(0)

    def setBackButtonText(self, value):
        self._setString(0, value)
        return

    def getCurrentCollection(self):
        return self._getString(1)

    def setCurrentCollection(self, value):
        self._setString(1, value)
        return

    def getIsCompleted(self):
        return self._getBool(2)

    def setIsCompleted(self, value):
        self._setBool(2, value)
        return

    def getIsTutorial(self):
        return self._getBool(3)

    def setIsTutorial(self, value):
        self._setBool(3, value)
        return

    def getIsError(self):
        return self._getBool(4)

    def setIsError(self, value):
        self._setBool(4, value)
        return

    def getPage(self):
        return self._getNumber(5)

    def setPage(self, value):
        self._setNumber(5, value)
        return

    def getTabs(self):
        return self._getArray(6)

    def setTabs(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getTabsType():
        return TabModel

    def getItems(self):
        return self._getArray(7)

    def setItems(self, value):
        self._setArray(7, value)
        return

    @staticmethod
    def getItemsType():
        return ItemModel

    def getMaxItemsCount(self):
        return self._getNumber(8)

    def setMaxItemsCount(self, value):
        self._setNumber(8, value)
        return

    def getReceivedItemsCount(self):
        return self._getNumber(9)

    def setReceivedItemsCount(self, value):
        self._setNumber(9, value)
        return

    def getPrevReceivedItemsCount(self):
        return self._getNumber(10)

    def setPrevReceivedItemsCount(self, value):
        self._setNumber(10, value)
        return

    def getRewardsInfo(self):
        return self._getArray(11)

    def setRewardsInfo(self, value):
        self._setArray(11, value)
        return

    @staticmethod
    def getRewardsInfoType():
        return RewardInfoModel

    def getGeneralBackground(self):
        return self._getString(12)

    def setGeneralBackground(self, value):
        self._setString(12, value)
        return

    def getPagesBackgrounds(self):
        return self._getArray(13)

    def setPagesBackgrounds(self, value):
        self._setArray(13, value)
        return

    @staticmethod
    def getPagesBackgroundsType():
        return PageBackgroundsModel

    def _initialize(self):
        super(CollectionViewModel, self)._initialize()
        self._addStringProperty('backButtonText', '')
        self._addStringProperty('currentCollection', 'defaultConfig')
        self._addBoolProperty('isCompleted', False)
        self._addBoolProperty('isTutorial', True)
        self._addBoolProperty('isError', False)
        self._addNumberProperty('page', -1)
        self._addArrayProperty('tabs', Array())
        self._addArrayProperty('items', Array())
        self._addNumberProperty('maxItemsCount', 0)
        self._addNumberProperty('receivedItemsCount', 0)
        self._addNumberProperty('prevReceivedItemsCount', 0)
        self._addArrayProperty('rewardsInfo', Array())
        self._addStringProperty('generalBackground', '')
        self._addArrayProperty('pagesBackgrounds', Array())
        self.onViewLoaded = self._addCommand('onViewLoaded')
        self.onSetItemReceived = self._addCommand('onSetItemReceived')
        self.onSetRewardReceived = self._addCommand('onSetRewardReceived')
        self.onSetProgressItemsReceived = self._addCommand('onSetProgressItemsReceived')
        self.onOpenItemPreview = self._addCommand('onOpenItemPreview')
        self.onFinishTutorial = self._addCommand('onFinishTutorial')
        self.onTabSelected = self._addCommand('onTabSelected')
        self.onPageChanged = self._addCommand('onPageChanged')
        self.onClose = self._addCommand('onClose')
        return
