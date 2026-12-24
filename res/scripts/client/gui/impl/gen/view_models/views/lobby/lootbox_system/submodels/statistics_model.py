# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/submodels/statistics_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.submodels.rewards_categories_model import RewardsCategoriesModel

class StatisticsModel(ViewModel):
    __slots__ = ('onReset', 'onUpdateResetState')

    def __init__(self, properties=5, commands=2):
        super(StatisticsModel, self).__init__(properties=properties, commands=commands)
        return

    def getEventName(self):
        return self._getString(0)

    def setEventName(self, value):
        self._setString(0, value)
        return

    def getOpenedCount(self):
        return self._getNumber(1)

    def setOpenedCount(self, value):
        self._setNumber(1, value)
        return

    def getIsResetCompleted(self):
        return self._getBool(2)

    def setIsResetCompleted(self, value):
        self._setBool(2, value)
        return

    def getCategories(self):
        return self._getArray(3)

    def setCategories(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getCategoriesType():
        return RewardsCategoriesModel

    def getPluginPath(self):
        return self._getString(4)

    def setPluginPath(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(StatisticsModel, self)._initialize()
        self._addStringProperty('eventName', '')
        self._addNumberProperty('openedCount', 0)
        self._addBoolProperty('isResetCompleted', False)
        self._addArrayProperty('categories', Array())
        self._addStringProperty('pluginPath', '')
        self.onReset = self._addCommand('onReset')
        self.onUpdateResetState = self._addCommand('onUpdateResetState')
        return
